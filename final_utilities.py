import pygame
import random

w_width = 1000
w_height = 500

class Cat(pygame.sprite.Sprite):
    def __init__(self, x y):
    


def load_world(screen):  
    for i in range(5):
        yarn = pygame.image.load('fish_brown_outline.png')
        x = random.randint(0,w_width)
        y = random.randint(0,w_height)
        screen.blit(yarn,(x,y))
        #need to create yarn first
        
