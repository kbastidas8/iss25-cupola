import pygame
from nasa_api import download_first_image
class CupolaView:
    def __init__(self, width, height, font):
        self.width = width
        self.height = height
        self.font = font
        self.image = None
        self.metadata = {}
    def load_location(self, query):
        try:
            path, md = download_first_image(query)
            img = pygame.image.load(path)
            img = pygame.transform.smoothscale(img, (self.width-200, self.height-240))
            self.image = img
            self.metadata = md
        except Exception as e:
            print('Error loading location:', e)
            self.image = None
            self.metadata = {'title':'No data','description':'Could not load image.'}
    def draw(self, screen):
        border_rect = pygame.Rect(60, 40, self.width-120, self.height-120)
        pygame.draw.rect(screen, (20,20,20), (0,0,self.width,self.height))
        pygame.draw.ellipse(screen, (10,10,10), border_rect.inflate(40,40))
        pygame.draw.rect(screen, (60,60,60), border_rect, border_radius=30)
        if self.image:
            screen.blit(self.image, (border_rect.left+20, border_rect.top+20))
    def draw_popup(self, screen):
        popup = pygame.Surface((520,160), pygame.SRCALPHA)
        popup.fill((0,0,0,200))
        screen.blit(popup, (self.width - 540, 60))
        title = self.font.render('Metadata: ' + (self.metadata.get('title') or '—'), True, (255,255,255))
        screen.blit(title, (self.width - 520, 80))
        desc = self.metadata.get('description', '')
        words = desc.split()
        lines = []
        line = ''
        for w in words[:120]:
            if len(line + ' ' + w) > 60:
                lines.append(line)
                line = w
            else:
                line = (line + ' ' + w).strip()
        if line:
            lines.append(line)
        for i,l in enumerate(lines[:4]):
            screen.blit(self.font.render(l, True, (200,200,200)), (self.width - 520, 110 + i*22))
