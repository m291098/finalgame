import pygame
import random

class Fish(pygame.sprite.Sprite):
    def __init__(self, x, y):
        self.image = pygame.transform.scale(pygame.image.load("fish.png"), (32,32))
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        
    def spawn_fish(self, walls):
        fish_spots = []
        
        while len(fish_spots) < 3:
            x = random.randint(100, 900)
            y = random.randint(200, 500)
            
            collides = False
            for wall in walls:
                if wall.left - 32 < x and wall.right + 32 > x and wall.top - 32 < y and wall.bottom + 32 > y:
                    collides = True
            if collides == False:
                fish_spots.append((x,y))
        return fish_spots
        