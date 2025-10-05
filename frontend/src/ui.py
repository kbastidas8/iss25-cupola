import pygame
class Button:
    def __init__(self, rect, text, font, callback=None):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = font
        self.callback = callback
    def draw(self, surf):
        pygame.draw.rect(surf, (80,80,140), self.rect, border_radius=8)
        txt = self.font.render(self.text, True, (255,255,255))
        surf.blit(txt, (self.rect.x+10, self.rect.y+8))
    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                if self.callback:
                    self.callback()
