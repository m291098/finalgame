import pygame
from final_utilities import *
from thecat import *
import time

clock = pygame.time.Clock()
pygame.init()

w_width = 1000
w_height = 600

screen = pygame.display.set_mode((w_width,w_height))
pygame.display.set_caption("Kitten in the Kitchen")
QUIT = 256

game_background = create_background(screen)
cat = Cat(500,132)
loadingscrn = create_loadingscreen(screen)
walls = define_walls()

"""my_font = pygame.font.Font("cutefont.otf",100)
text = my_font.render("Kitten in the Kitchen", True,(250,250,250))
text_rect = text.get_rect()
text_rect.center = (500,250)

my_font2 = pygame.font.Font("cutefont.otf",40)
text2 = my_font2.render("Press the Space Bar to begin", True,(250,250,250))
text2_rect = text2.get_rect()
text2_rect.center = (500,400)"""

running = True
while running:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    screen.fill((18,24,36))
    screen.blit(loadingscrn, (0,0))
    pygame.display.flip()
    
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    cat.handle_event(event)
    cat.update(walls)

    screen.fill((18, 24, 36))
    screen.blit(game_background, (0,100))
    cat.draw(screen)
    pygame.display.flip()
    clock.tick(50)
    
pygame.quit()