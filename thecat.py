import pygame
from final_utilities import *
CAT_SPEED = 10

class Cat(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        spritesheet = pygame.transform.scale2x(pygame.image.load('playercat.png'))
        self.catimages = []
        for i in range(7):
            surf = pygame.Surface((64,64),pygame.SRCALPHA)
            surf.blit(spritesheet, (0,0), (i*64, 0, 64, 64))
            self.catimages.append(surf)
        self.image = self.catimages[0]
        self.imageindex = 0
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.vx = 0
        self.vy = 0
        self.going_left = False
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.vy -= 0.5* CAT_SPEED
            if event.key == pygame.K_DOWN:
                self.vy += 0.5* CAT_SPEED
            if event.key == pygame.K_LEFT:
                self.vx -= 0.5* CAT_SPEED
                self.going_left = True
            if event.key == pygame.K_RIGHT:
                self.vx += 0.5* CAT_SPEED
                self.going_left = False
        
        if event.type == pygame.KEYUP:
            self.vy = 0
            self.vx = 0
            
    
    def update(self, walls):
        self.imageindex += 1
        if self.imageindex >= 7:
            self.imageindex = 0
        self.image = self.catimages[self.imageindex]
        
        if self.going_left == True:
            self.image = pygame.transform.flip(self.image, True, False)
        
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
        
        self.rect.x += self.vx                   
        for wall in walls:
            if self.rect.colliderect(wall):
                if self.rect.right >= wall.left and self.rect.left < wall.right and self.vx > 0:
                    self.rect.right = wall.left
                elif self.rect.left <= wall.right and self.rect.right > wall.left and self.vx < 0:
                    self.rect.left = wall.right
                       
        self.rect.y += self.vy
        for wall in walls:
            if self.rect.colliderect(wall):
                if self.rect.top <= wall.bottom and self.rect.bottom > wall.top and self.vy < 0:
                    self.rect.top = wall.bottom
                elif self.rect.bottom >= wall.top and self.rect.top < wall.bottom and self.vy > 0:
                    self.rect.bottom = wall.top

      
    def draw(self, screen):
        screen.blit(self.image, self.rect)