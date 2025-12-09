from .enemies import Enemy

class EnemyManager:
    def __init__(self, cols=8, rows=3, start_x=50, start_y=50, h_spacing=10, v_spacing=10, speed=1, screen_width=800):
        self.enemies = []
        self.cols = cols
        self.rows = rows
        self.start_x = start_x
        self.start_y = start_y
        self.h_spacing = h_spacing
        self.v_spacing = v_spacing
        self.speed = speed
        self.direction = 1  # 1 => right, -1 => left
        self.drop_amount = 20
        self.screen_width = screen_width
        self._create_grid()

    def _create_grid(self):
        for r in range(self.rows):
            for c in range(self.cols):
                x = self.start_x + c * (40 + self.h_spacing)
                y = self.start_y + r * (28 + self.v_spacing)
                self.enemies.append(Enemy(x, y))

    def update(self):
        dx = self.speed * self.direction
        # move horizontally
        for e in self.enemies:
            e.x += dx
            e.update_rect()

        # check bounds
        hit_left = any(e.x <= 0 for e in self.enemies)
        hit_right = any(e.x + e.width >= self.screen_width for e in self.enemies)
        if hit_left or hit_right:
            # move down and reverse
            for e in self.enemies:
                e.y += self.drop_amount
                e.update_rect()
            self.direction *= -1
            # optionally increase speed
            self.speed *= 1.05

    def draw(self, renderer):
        for e in self.enemies:
            renderer.draw(e)

    def check_collision(self, projectile, collision_fn):
        # collision_fn(a, b) -> True/False
        for e in list(self.enemies):
            if collision_fn(e, projectile):
                self.enemies.remove(e)
                return e
        return None

    def is_empty(self):
        return len(self.enemies) == 0
