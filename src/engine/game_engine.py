import pygame
import os
from .renderer import Renderer
from .collision import rects_collide
from objects.player import Player
from objects.projectile import Projectile
from objects.enemy_manager import EnemyManager
from ui.menu import Menu
from ui.hud import HUD


class GameEngine:
    def __init__(self, config):
        self.config = config
        self.width = config.get("screen_width", 800)
        self.height = config.get("screen_height", 600)
        self.fps = config.get("fps", 60)
        self.title = config.get("title", "Space Invaders")

        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption(self.title)
        self.clock = pygame.time.Clock()

        self.renderer = Renderer(self.screen)

        # Entities
        self.player = Player(self.width // 2 - 25, self.height - 60)
        self.projectiles = []
        self.enemies = EnemyManager(
            cols=8, rows=3, start_x=50, start_y=40, screen_width=self.width
        )

        # UI / states
        self.state = "MENU"  # MENU | PLAYING | PAUSED | LEVEL_TRANSITION
        self.menu = Menu(
            self.screen,
            self.width,
            self.height,
            [("Новая игра", "new_game"), ("Выйти", "exit")],
            title=self.title,
        )
        self.pause_menu = Menu(
            self.screen,
            self.width,
            self.height,
            [("Продолжить", "continue"), ("Главное меню", "main_menu")],
            title="Пауза",
        )
        # difficulty selection menu (appears after choosing New Game)
        self.difficulty_menu = Menu(
            self.screen,
            self.width,
            self.height,
            [("Лёгкий", "easy"), ("Средний", "medium"), ("Сложный", "hard")],
            title="Сложность",
        )
        self.hud = HUD(self.screen, self.width, self.height)

        # level progression
        self.level = 1
        self.level_transition_end = 0  # timestamp in ms when transition ends
        self.level_transition_duration = 1200  # ms

        self.running = True

        pygame.mixer.init()
        self.shoot_sound = None
        self.explosion_sound = None
        self.load_sounds()

    def load_sounds(self):
        try:
            sounds_path = os.path.join(os.path.dirname(__file__), "..", "sounds")

            shot_path = os.path.join(sounds_path, "shot.wav")
            if os.path.exists(shot_path):
                self.shoot_sound = pygame.mixer.Sound(shot_path)

            explosion_path = os.path.join(sounds_path, "explosion.wav")
            if os.path.exists(explosion_path):
                self.explosion_sound = pygame.mixer.Sound(explosion_path)

        except Exception as e:
            print(f"Ошибка загрузки звуков: {e}")

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            # MENU state
            if self.state == "MENU":
                action = self.menu.handle_event(event)
                if action == "new_game":
                    # go to difficulty selection before starting
                    self.state = "DIFFICULTY"
                elif action == "exit":
                    self.running = False
                continue

            if self.state == "DIFFICULTY":
                action = self.difficulty_menu.handle_event(event)
                if action in ("easy", "medium", "hard"):
                    # start a new game with selected difficulty
                    self.reset_game(difficulty=action)
                    self.state = "PLAYING"
                continue

            # PAUSED state: use pause_menu
            if self.state == "PAUSED":
                action = self.pause_menu.handle_event(event)
                if action == "continue":
                    self.state = "PLAYING"
                elif action == "main_menu":
                    self.state = "MENU"
                continue

            # PLAYING state input
            if self.state == "PLAYING" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.state = "PAUSED"
                    continue
                if event.key == pygame.K_SPACE:
                    proj = self.player.shoot()
                    if proj:
                        self.projectiles.append(proj)
                        if self.shoot_sound:
                            self.shoot_sound.play()

            # During level transition we generally ignore other inputs

    def update(self):
        # handle level transition timer
        if self.state == "LEVEL_TRANSITION":
            now = pygame.time.get_ticks()
            if now >= self.level_transition_end:
                # spawn next level and resume playing using difficulty base params
                cols = min(
                    12, self.base_cols + (self.level - 1)
                )  # increase columns gradually
                rows = min(6, self.base_rows + (self.level - 1) // 2)
                speed = self.base_speed + (self.level - 1) * 0.15
                self.enemies = EnemyManager(
                    cols=cols,
                    rows=rows,
                    start_x=50,
                    start_y=40,
                    screen_width=self.width,
                    speed=speed,
                )
                self.projectiles = []
                self.state = "PLAYING"
            return

        if self.state != "PLAYING":
            return

        keys = pygame.key.get_pressed()
        self.player.handle_input(keys, self.width)
        self.player.update()

        for p in list(self.projectiles):
            p.update()
            if p.y < -10 or p.y > self.height + 10:
                try:
                    self.projectiles.remove(p)
                except ValueError:
                    pass
            else:
                # check collisions with enemies
                hit = self.enemies.check_collision(p, rects_collide)
                if hit:
                    try:
                        self.projectiles.remove(p)
                    except ValueError:
                        pass
                    self.player.score += 100
                    if self.explosion_sound:
                        self.explosion_sound.play()

        # update enemies movement
        self.enemies.update()

        for enemy in self.enemies.enemies:
            if enemy.y + enemy.height >= self.player.y:
                self.player.lives -= 1
                if self.player.lives <= 0:
                    self.state = "MENU"
                return

        # check level completion
        if self.enemies.is_empty():
            # next level
            self.level += 1
            self.level_transition_end = (
                pygame.time.get_ticks() + self.level_transition_duration
            )
            self.state = "LEVEL_TRANSITION"
            # clear projectiles and reposition player
            self.projectiles = []
            self.player.x = self.width // 2 - self.player.width // 2
            self.player.update_rect()

    def draw(self):
        self.renderer.clear()
        if self.state == "MENU":
            self.menu.draw()
            self.renderer.present()
            return

        if self.state == "DIFFICULTY":
            self.difficulty_menu.draw()
            self.renderer.present()
            return

        self.renderer.draw(self.player)
        for p in self.projectiles:
            self.renderer.draw(p)
        # draw enemies
        self.enemies.draw(self.renderer)
        # draw HUD (score, lives)
        try:
            self.hud.draw(self.player.score, self.player.lives)
        except Exception:
            pass

        # draw level transition message overlay
        if self.state == "LEVEL_TRANSITION":
            try:
                # HUD helper draws centered message
                self.hud.draw_center_message(f"Уровень {self.level}")
            except Exception:
                pass

        if self.state == "PAUSED":
            # draw pause menu overlay
            self.pause_menu.draw()

        self.renderer.present()

    def reset_game(self, difficulty: str = "medium"):
        # reset player, projectiles, enemies, score
        self.difficulty = difficulty
        self.player = Player(self.width // 2 - 25, self.height - 60)
        self.projectiles = []
        self.level = 1
        self.player.score = 0

        # map difficulty to base parameters
        cfg_lives = self.config.get("initial_lives", 3)
        if difficulty == "easy":
            base_cols, base_rows, base_speed = 6, 3, 0.8
            lives = max(1, cfg_lives + 1)
        elif difficulty == "hard":
            base_cols, base_rows, base_speed = 10, 4, 1.4
            lives = max(1, cfg_lives - 1)
        else:  # medium
            base_cols, base_rows, base_speed = 8, 3, 1.0
            lives = max(1, cfg_lives)

        self.player.lives = lives
        # store base parameters for level progression
        self.base_cols = base_cols
        self.base_rows = base_rows
        self.base_speed = base_speed

        # spawn initial enemy wave for level 1
        self.enemies = EnemyManager(
            cols=base_cols,
            rows=base_rows,
            start_x=50,
            start_y=40,
            screen_width=self.width,
            speed=base_speed,
        )

    def run(self):
        while self.running:
            self.clock.tick(self.fps)
            self.handle_events()
            self.update()
            self.draw()
