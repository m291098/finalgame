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
cat = Cat(500,150)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    cat.handle_event(event)
    cat.update()

    screen.fill((18, 24, 36))
    screen.blit(game_background, (0,100))
    cat.draw(screen)
    pygame.display.flip()
    clock.tick(50)
    
pygame.quit()