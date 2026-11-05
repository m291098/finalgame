import pygame

CAT_SPEED = 3


class Cat(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        spritesheet = pygame.image.load('playercat.png')
        self.catimages = []
        for i in range(7):
            surf = pygame.Surface((32,32),pygame.SRCALPHA)
            surf.blit(spritesheet, (0,0), (i*32, 0, 32, 32))
            self.catimages.append(surf)
        self.image = self.catimages[0]
        self.imageindex = 0
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.vx = 0
        self.vy = 0
    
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
        self.imageindex += 1
        if self.imageindex >= 7:
            self.imageindex = 0
        self.image = self.catimages[self.imageindex]
        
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