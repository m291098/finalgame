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
   
        for i in range(5):
            yarn = pygame.image.load('fish_brown_outline.png')
            x = random.randint(0,w_width-64)
            y = random.randint(0,w_height-64)
            screen.blit(yarn,(x,y))

    
    
    pygame.display.flip()
    
pygame.quit()