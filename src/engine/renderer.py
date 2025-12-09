import pygame

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.bg_color = (10, 10, 30)

    def clear(self):
        self.screen.fill(self.bg_color)

    def draw(self, obj):
        # Each object exposes a `rect` and `color` / or `image`
        if hasattr(obj, "image") and obj.image is not None:
            self.screen.blit(obj.image, obj.rect)
        else:
            pygame.draw.rect(self.screen, getattr(obj, "color", (255,255,255)), obj.rect)

    def present(self):
        pygame.display.flip()
