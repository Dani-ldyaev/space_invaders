import pygame
from .game_object import GameObject

class Enemy(GameObject):
    def __init__(self, x, y, width=40, height=28):
        super().__init__(x, y, width, height)
        self.color = (200, 50, 50)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def update(self):
        pass
