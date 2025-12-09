class GameObject:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = (x, y, width, height)  # placeholder; updated in subclasses

    def update_rect(self):
        try:
            # if using pygame.Rect
            self.rect.topleft = (self.x, self.y)
        except Exception:
            self.rect = (self.x, self.y, self.width, self.height)

    def update(self):
        pass

    def draw(self, surface):
        pass
