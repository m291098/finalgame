import pygame
from final_utilities import *
import random

class Evil(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        spritesheet = pygame.transform.scale2x(pygame.image.load('evilcat.png'))
        self.catimages = []
        for i in range(7):
            surf = pygame.Surface((64,64),pygame.SRCALPHA)
            surf.blit(spritesheet, (0,0), (i*64, 0, 64, 64))
            self.catimages.append(surf)
        self.image = self.catimages[0]
        self.imageindex = 0
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.speed = 5
        self.going_left = False
            
    
    def update(self, walls, cat):
        self.imageindex += 1
        if self.imageindex >= 7:
            self.imageindex = 0
        self.image = self.catimages[self.imageindex]
                    
        #moving towards player cat in x direction
        if cat.rect.x > self.rect.x:
            self.rect.x += self.speed
        elif cat.rect.x < self.rect.x:
            self.rect.x -= self.speed
            self.going_left = True
        
        if self.going_left == True:
            self.image = pygame.transform.flip(self.image, True, False)
                        
        for wall in walls:
            if self.rect.colliderect(wall):
                if cat.rect.x > self.rect.x:
                    self.rect.x -= self.speed
                else:
                    self.rect.x += self.speed
                    
        #moving towards cat in y direction
        if cat.rect.y > self.rect.y:
            self.rect.y += self.speed
        elif cat.rect.y < self.rect.y:
            self.rect.x -= self.speed
            
        for wall in walls:
            if self.rect.colliderect(wall):
                if cat.rect.y > self.rect.y:
                    self.rect.y -= self.speed
                else:
                    self.rect.y += self.speed
  
        if self.rect.top < 100:
            self.rect.top = 100
            self.vy = 0 
        if self.rect.bottom > 600:
            self.rect.bottom = 600
            self.vy = 0      
        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = 0            
        if self.rect.right > 1000:
            self.rect.right = 1000
            self.vx = 0
            
            
    def draw(self, screen):
        screen.blit(self.image, self.rect)