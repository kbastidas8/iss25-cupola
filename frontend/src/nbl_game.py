import pygame
class NBLGame:
    def __init__(self, width, height, font):
        self.width = width
        self.height = height
        self.font = font
        self.mass_astronaut = 80.0
        self.buoyancy_force = 780.0
        self.g = 9.81
        self.weights = []
        self.depth = 0.0
        self.maxdepth = 8.0
        self.target_depth = 4.5
        self.tolerance = 0.4
        self.time_left = 90
        self.last_update = pygame.time.get_ticks()
    def add_weight(self, w):
        self.weights.append(w)
    def remove_weight(self):
        if self.weights:
            self.weights.pop()
    def update(self):
        now = pygame.time.get_ticks()
        dt = (now - self.last_update) / 1000.0
        self.last_update = now
        net_force = (self.mass_astronaut * self.g) - self.buoyancy_force + sum(self.weights) * self.g
        k = 0.0015
        self.depth += k * net_force * dt
        if self.depth < 0: self.depth = 0
        if self.depth > self.maxdepth: self.depth = self.maxdepth
        self.time_left -= dt
    def draw(self, screen):
        pool_rect = pygame.Rect(60, 80, self.width-120, self.height-220)
        pygame.draw.rect(screen, (10,30,70), pool_rect)
        y = pool_rect.top + int((self.depth / self.maxdepth) * pool_rect.height)
        pygame.draw.circle(screen, (200,200,200), (pool_rect.centerx, y), 18)
        status = f"Depth: {self.depth:.2f}m | Target: {self.target_depth}m | Time: {int(self.time_left)}s"
        screen.blit(self.font.render(status, True, (255,255,255)), (70, 30))
        if abs(self.depth - self.target_depth) <= self.tolerance:
            bar = pygame.Rect(70, self.height-60, 200, 24)
            pygame.draw.rect(screen, (0,180,0), bar)
        else:
            bar = pygame.Rect(70, self.height-60, 200, 24)
            pygame.draw.rect(screen, (180,0,0), bar)
