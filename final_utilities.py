import pygame
import random

width = 1000
height = 600

def quit_game():
    pygame.quit()
    exit(0)

def create_background(screen):
    background = pygame.Surface((width, height))
    kitchen = pygame.image.load("kitchen.jpg")
    background.blit(kitchen,(0,0))
    return background

def create_loadingscreen(screen):
    loading_screen = pygame.Surface((width, height))
    loading_img = pygame.image.load("loadingscreen.jpg")
    loading_screen.blit(loading_img, (0,0))
    return loading_screen

def define_walls():
    walls= [
        pygame.Rect(0,100,450,100),
        pygame.Rect(550,100,450,100),
        pygame.Rect(0,200,75,330),
        pygame.Rect(200,300,200,120),
        pygame.Rect(400,340,50,80),
        pygame.Rect(750,300,100,150),
        pygame.Rect(925,200,75,330),
        pygame.Rect(0,520,450,70),
        pygame.Rect(600,520,400,75)
        ]
    return walls