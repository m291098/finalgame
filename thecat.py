import pygame

CAT_SPEED = 2

class Cat(pygame.sprite.Sprite):
    def __init__(self, x y):
    
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.vy -= CAT_SPEED
            if event.key == pygame.K_DOWN:
                self.vy += CAT_SPEED
            if event.key == pygame.K_LEFT:
                self.vx -= CAT_SPEED
            if event.key == pygame.K_RIGHT:
                self.vx += CAT_SPEED
    
    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        
        if self.rect.top < 0:
            self.rect.top = 0
            self.vy = 0
        
        if self.rect.bottom > 640:
            self.rect.bottom = 640
            self.vy = 0
        
        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = 0
            
        if self.rect.right > 640:
            self.rect.right = 640
            self.vx = 0
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)