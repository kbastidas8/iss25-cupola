import pygame, sys
from cupola_view import CupolaView
from nbl_game import NBLGame
from ui import Button
WIDTH, HEIGHT = 1200, 720
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Cupola: ISS 25')
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 24)
    cupola = CupolaView(WIDTH, HEIGHT, font)
    nbl = NBLGame(WIDTH, HEIGHT, font)
    cupola.load_location('Earth from ISS')
    show_popup = False
    mode = 'cupola'
    def switch_mode():
        nonlocal mode
        mode = 'nbl' if mode=='cupola' else 'cupola'
    btn = Button((20,20,220,36), 'Toggle Mode (Cupola/NBL)', font, callback=switch_mode)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    show_popup = not show_popup
                if event.key == pygame.K_w:
                    nbl.add_weight(1.0)
                if event.key == pygame.K_s:
                    nbl.remove_weight()
                if event.key == pygame.K_l:
                    cupola.load_location('Himalayas')
            btn.handle(event)
        screen.fill((0,0,0))
        if mode == 'cupola':
            cupola.draw(screen)
            if show_popup:
                cupola.draw_popup(screen)
        else:
            nbl.update()
            nbl.draw(screen)
        btn.draw(screen)
        pygame.display.flip()
        clock.tick(30)
if __name__ == '__main__':
    main()
