import pygame

class Menu:
    def __init__(self, screen, width, height, options, title="Space Invaders"):
        self.screen = screen
        self.width = width
        self.height = height
        # options: list of tuples (label, action_key)
        self.options = options
        self.selected = 0
        self.title = title
        self.instructions = "Use ↑/↓ or W/S and Enter"
        # fonts
        self.title_font = pygame.font.SysFont(None, 64)
        self.option_font = pygame.font.SysFont(None, 36)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(self.options)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(self.options)
            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                return self.options[self.selected][1]
        return None

    def draw(self):
        # background will be cleared by caller, but ensure consistent look
        self.screen.fill((10, 10, 30))
        # title
        title_surf = self.title_font.render(self.title, True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(self.width // 2, self.height // 4))
        self.screen.blit(title_surf, title_rect)

        # options
        for idx, (label, _) in enumerate(self.options):
            color = (255, 220, 80) if idx == self.selected else (200, 200, 200)
            surf = self.option_font.render(label, True, color)
            rect = surf.get_rect(center=(self.width // 2, self.height // 2 + idx * 50))
            self.screen.blit(surf, rect)

        instr_surf = self.option_font.render(self.instructions, True, (150, 150, 150))
        instr_rect = instr_surf.get_rect(center=(self.width // 2, self.height - 40))
        self.screen.blit(instr_surf, instr_rect)
