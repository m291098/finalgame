import pygame
from final_utilities import *
from thecat import *
import time
from fish_spawn import *
from evilcat import *

clock = pygame.time.Clock()
pygame.init()

w_width = 1000
w_height = 600
screen = pygame.display.set_mode((w_width,w_height))
pygame.display.set_caption("Kitten in the Kitchen")
QUIT = 256

#background music
pygame.mixer.music.load('bgmusic.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.5)

#loading screens
game_background = create_background(screen)
loadingscrn = create_loadingscreen(screen)
instructions = create_instructions(screen)

#game elements
walls = define_walls()
cat = Cat(500,232)
fish = Fish(0,0)
spawn_fish = fish.spawn_fish(walls)
evil_cat = Evil(150, 400)
evil_cat2 = Evil(800, 200)
evil_cat3 = Evil(500,232)
evil_cat4 = Evil(700, 300)

#initialize scores
fish_collected = 0
high_score = 0
total_time = 26

#font and sounds
font = pygame.font.Font("cutefont.otf",50)
collect = pygame.mixer.Sound('collect.mp3')
stolen = pygame.mixer.Sound('stolen.mp3')
caught = pygame.mixer.Sound('caught.mp3')
spawn = pygame.mixer.Sound('spawn.mp3')

#intro screen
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


#game instructions
running = True
while running:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
                
    screen.fill((18,24,36))
    screen.blit(instructions, (0,0))
    hs_text = font.render(f"HIGH SCORE  {high_score}", True, (255,255,255))
    hs_text_rect = hs_text.get_rect()
    hs_text_rect.center = (375,400)
    screen.blit(hs_text, hs_text_rect.center)
    pygame.display.flip()
    

#actual game loop
whygameover = ''
running = True
starting_time = pygame.time.get_ticks() #starting to count time here
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        cat.handle_event(event)
    cat.update(walls)

    time_passed = (pygame.time.get_ticks() - starting_time)/1000 #bc recorded in milliseconds
    time_left = total_time - time_passed
    
    #game ends if timer runs out
    if time_left <=0:
        whygameover = 'You ran out of time'
        running = False
    
    for spot in spawn_fish[:]:
        if cat.rect.collidepoint(spot):
            pygame.mixer.Sound.play(collect)
            spawn_fish.remove(spot)
            fish_collected += 1

#evil cat enters the game after 3 seconds
    if time_left <= 23:
        evil_cat.update(walls, cat)
        
        #game ends if evil cat catches you
        if cat.rect.colliderect(evil_cat.rect):
            pygame.mixer.Sound.play(caught)
            gameoverwhy = 'Evil cat got you'
            running = False
            
    #evil cat can steal fish from you    
    for spot in spawn_fish[:]:
        if evil_cat.rect.collidepoint(spot):
            pygame.mixer.Sound.play(stolen)
            spawn_fish.remove(spot)
            fish_collected -= 1 

            
     #making a second evil cat with 18 seconds left
    if time_left <=18:
        evil_cat4.update(walls, cat)
        
        if cat.rect.colliderect(evil_cat4.rect):
            pygame.mixer.Sound.play(caught)
            gameoverwhy = 'Evil cat got you'
            running = False
                     
    for spot in spawn_fish[:]:
        if evil_cat4.rect.collidepoint(spot):
            pygame.mixer.Sound.play(stolen)
            spawn_fish.remove(spot)
            fish_collected -= 1
            
    #making a second evil cat with 12 seconds left
    if time_left <=12:
        evil_cat2.update(walls, cat)
        
        if cat.rect.colliderect(evil_cat2.rect):
            pygame.mixer.Sound.play(caught)
            gameoverwhy = 'Evil cat got you'
            running = False
                     
    for spot in spawn_fish[:]:
        if evil_cat2.rect.collidepoint(spot):
            pygame.mixer.Sound.play(stolen)
            spawn_fish.remove(spot)
            fish_collected -= 1
    
     #making a third evil cat with 5 seconds left
    if time_left <=5:
        evil_cat3.update(walls, cat)
        
        if cat.rect.colliderect(evil_cat3.rect):
            pygame.mixer.Sound.play(caught)
            gameoverwhy = 'Evil cat got you'
            running = False
                     
    for spot in spawn_fish[:]:
        if evil_cat3.rect.collidepoint(spot):
            pygame.mixer.Sound.play(stolen)
            spawn_fish.remove(spot)
            fish_collected -= 1
 
    if len(spawn_fish) == 0:
        spawn_fish = fish.spawn_fish(walls)

    screen.fill((18, 24, 36))
    screen.blit(game_background, (0,100))
    for x, y in spawn_fish:
        screen.blit(fish.image, (x-16, y-16))
    cat.draw(screen)
    #drawing evil cat after 3 seconds
    if time_left <= 23:
        pygame.mixer.Sound.play(spawn)
        evil_cat.draw(screen)
        
    if time_left <=18:
        pygame.mixer.Sound.play(spawn)
        evil_cat4.draw(screen)
        
    #drawing second evil cat with 22s left
    if time_left <=12:
        pygame.mixer.Sound.play(spawn)
        evil_cat2.draw(screen)
        
    if time_left <=5:
        pygame.mixer.Sound.play(spawn)
        evil_cat3.draw(screen)
    
    #score at top of screen
    score_text = font.render("FISH COLLECTED  " + str(fish_collected), True, (255,255,255))
    score_text_rect = score_text.get_rect()
    score_text_rect.center = (30,35)
    screen.blit(score_text, (30,35))
    
    #timer at top of screen
    timer_text = font.render("TIME LEFT " + str(int(time_left)), True, (255,255,255))
    timer_text_rect = timer_text.get_rect()
    timer_text_rect.center = (700,35)
    screen.blit(timer_text, (700,35))
    
    pygame.display.flip()
    clock.tick(50)

if fish_collected > high_score:
    high_score = fish_collected
    
#game over screen
running = True
while running:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    
    screen.fill((18,24,36))
#Game Over title
    end_text = font.render("GAME OVER", True, (255,80,80))
    end_rect = end_text.get_rect(center = (500, 150))
    screen.blit(end_text, end_rect)

#reason game is over
    why_text = font.render(gameoverwhy, True, (255,255,255))
    why_rect = why_text.get_rect(center = (500, 300))
    screen.blit(why_text, why_rect)
#fish collected score    
    collected_text = font.render("FISH COLLECTED  " + str(fish_collected), True, (255,255,255))
    collected_rect = collected_text.get_rect(center = (500, 370))
    screen.blit(collected_text, collected_rect)
    
#display high score    
    high_text = font.render("HIGH SCORE  " + str(high_score), True, (255,255,255))
    high_rect = high_text.get_rect(center = (500, 440))
    screen.blit(high_text, high_rect)

    pygame.display.flip()

pygame.quit()