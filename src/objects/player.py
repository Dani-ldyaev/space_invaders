import pygame
from .game_object import GameObject
from .projectile import Projectile

class Player(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 50, 30)
        self.color = (50, 200, 50)
        self.speed = 5
        self.lives = 3
        self.score = 0
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def handle_input(self, keys, screen_width):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        # clamp
        self.x = max(0, min(self.x, screen_width - self.width))
        self.update_rect()

    def update(self):
        self.update_rect()

    def shoot(self):
        # spawn projectile from center-top of player
        px = self.x + self.width // 2 - 3
        py = self.y - 8
        return Projectile(px, py, -8)
