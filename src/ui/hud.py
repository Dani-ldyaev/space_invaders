import pygame

class HUD:
    def __init__(self, screen, width, height):
        self.screen = screen
        self.width = width
        self.height = height
        self.font = pygame.font.SysFont(None, 28)
        self.large_font = pygame.font.SysFont(None, 36)
        self.color = (230, 230, 230)

    def draw(self, score, lives):
        # Score (top-left)
        score_surf = self.font.render(f"Очки: {score}", True, self.color)
        self.screen.blit(score_surf, (10, 10))

        # Lives (top-right)
        lives_surf = self.font.render(f"Жизни: {lives}", True, self.color)
        rect = lives_surf.get_rect(topright=(self.width - 10, 10))
        self.screen.blit(lives_surf, rect)

    def draw_center_message(self, text):
        # helper to draw a big centered message (e.g., Game Over)
        surf = self.large_font.render(text, True, (255, 100, 100))
        rect = surf.get_rect(center=(self.width//2, self.height//2))
        self.screen.blit(surf, rect)
