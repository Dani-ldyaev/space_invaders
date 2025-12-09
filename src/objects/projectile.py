import pygame
from .game_object import GameObject

class Projectile(GameObject):
    def __init__(self, x, y, dy, width=6, height=12):
        super().__init__(x, y, width, height)
        self.dy = dy
        self.color = (255, 220, 50)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def update(self):
        self.y += self.dy
        self.update_rect()
