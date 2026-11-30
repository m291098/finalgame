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

def create_instructions(screen):
    instructions = pygame.Surface((width, height))
    instructions_img = pygame.image.load("instructions.jpg")
    instructions.blit(instructions_img, (0,0))
    return instructions

def create_gameover(screen):
    gameover = pygame.Surface((width, height))
    gameover_img = pygame.image.load()
    gameover.blit(gameover_img, (0,0))
    return gameover

def define_walls():
    walls= [
        pygame.Rect(0,100,435,50),
        pygame.Rect(565,100,450,50),
        pygame.Rect(0,200,60,330),
        pygame.Rect(210,310,175,75),
        pygame.Rect(385,348,48,36),
        pygame.Rect(765,305,70,115),
        pygame.Rect(940,200,75,330),
        pygame.Rect(0,532,435,70),
        pygame.Rect(615,532,400,75)
        ]
    return walls