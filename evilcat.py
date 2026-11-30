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
        #random starting speed, random direction to travel
        self.speed = random.randint(1, 10)
        self.vx = random.choice([-self.speed, self.speed])
        self.vy = random.choice([-self.speed, self.speed])
            
    
    def update(self, walls, cat):
        self.imageindex += 1
        if self.imageindex >= 7:
            self.imageindex = 0
        self.image = self.catimages[self.imageindex]
        
        
        if self.vx < 0:
            self.image = pygame.transform.flip(self.image, True, False)
                        
        self.rect.x += self.vx
        for wall in walls:
            if self.rect.colliderect(wall):
                    self.rect.x -= self.vx
                    self.vx = -self.vx
               #changing directions, bouncing off wall     
     
        self.rect.y += self.vy
        for wall in walls:
            if self.rect.colliderect(wall):
                    self.rect.y -= self.vy
                    self.vy = -self.vy
  
        if self.rect.top < 100:
            self.rect.top = 100
            self.vy = -self.vy
        if self.rect.bottom > 600:
            self.rect.bottom = 600
            self.vy = -self.vy
        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = -self.vx
        if self.rect.right > 1000:
            self.rect.right = 1000
            self.vx = -self.vx
            
            
    def draw(self, screen):
        screen.blit(self.image, self.rect)