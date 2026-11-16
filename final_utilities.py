import pygame
import random

width = 1000
height = 600


def create_background(screen):
    background = pygame.Surface((width, height))
    kitchen = pygame.image.load("kitchen.jpg")
    background.blit(kitchen,(0,0))
    return background