import pygame
from final_utilities import *

pygame.init()

w_width = 1000
w_height = 500

screen = pygame.display.set_mode((w_width,w_height))
pygame.display.set_caption("Final Game(Name TBD)")
QUIT = 256


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
   
        screen.fill((194,252,228))
        

    
    draw_cat(screen)
    pygame.display.flip()
    
pygame.quit()