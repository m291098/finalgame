import pygame
from final_utilities import *
from thecat import *
import time
from fish_spawn import *

clock = pygame.time.Clock()
pygame.init()

w_width = 1000
w_height = 600

screen = pygame.display.set_mode((w_width,w_height))
pygame.display.set_caption("Kitten in the Kitchen")
QUIT = 256

game_background = create_background(screen)
loadingscrn = create_loadingscreen(screen)
walls = define_walls()

cat = Cat(500,232)

fish = Fish(0,0)
spawn_fish = fish.spawn_fish(walls)
fish_collected = 0
font = pygame.font.Font("cutefont.otf",30)

running = True
while running:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    screen.fill((18,24,36))
    screen.blit(loadingscrn, (0,0))
    pygame.display.flip()
    
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        cat.handle_event(event)
    cat.update(walls)
    
    for spot in spawn_fish[:]:
        if cat.rect.collidepoint(spot):
            spawn_fish.remove(spot)
            fish_collected += 1
            
    if len(spawn_fish) == 0:
        spawn_fish = fish.spawn_fish(walls)
    

    screen.fill((18, 24, 36))
    screen.blit(game_background, (0,100))
    for x, y in spawn_fish:
        screen.blit(fish.image, (x-16, y-16))
    cat.draw(screen)
    score_text = font.render("Fish collected   " + str(fish_collected), True, (255,255,255))
    score_text_rect = score_text.get_rect()
    score_text_rect.center = (30,35)
    screen.blit(score_text, (30,35))
    pygame.display.flip()
    clock.tick(50)
    
pygame.quit()