import pygame
import sys
import os
import random 

from utils.classes import Rock, Laser

file_path = os.path.abspath(__file__) #Absolute path of main.py
dir_path = os.path.dirname(file_path) #Directory path of main.py

#Initializing/Loading pygame module
pygame.init() 

# SETTING GAME WINDOW
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
screen_w, screen_h = screen.get_size() #1920x1080 for my screen
pygame.display.set_caption("Space Shooter")
fps = 200
clock = pygame.time.Clock() #Measures how much time has passed between frames (in ms)


# BACKGROUND/GAME SCREEN
GAME_WIDTH = 600
GAME_HEIGHT = screen_h # 1080
GAME_LEFT = (screen_w - GAME_WIDTH)//2 # (1920-600)//2,  // gives int, / gives float
GAME_RIGHT = GAME_LEFT + GAME_WIDTH # 660+600

bkg_path = os.path.join(dir_path, "assets", "space_bkg.png")
bkg = pygame.image.load(bkg_path).convert_alpha()
bkg = pygame.transform.scale(bkg, (GAME_WIDTH, GAME_HEIGHT)) #scales the bkg image to 600x1080 resolution

game_exit = False
game_lost = False


# SPACESHIP
spaceship_path = os.path.join(dir_path, "assets", "spaceship.png")
spaceship = pygame.image.load(spaceship_path).convert_alpha() #convert_alpha() keeps image transparency

#get_rect() adds a rectangle around our sprite holding its dimensions and position
spaceship_rect = spaceship.get_rect() 

#Setting positions
spaceship_rect.centerx = (GAME_LEFT+GAME_RIGHT)//2 #places spaceship at the centre of game screen, centrex controls horizontal center
spaceship_rect.bottom = screen_h - 20

speed = 400


# ROCK
rock_path = os.path.join(dir_path, "assets", "rock.png")
rock = pygame.image.load(rock_path).convert_alpha()

#Rock spawning
rocks = [] # is an empty array
last_rock_spawn = 0
rock_spawn_delay = 1000 #in milliseconds, every 1sec rock will spawn


# LASER
laser_path = os.path.join(dir_path, "assets", "laser.png")
laser = pygame.image.load(laser_path).convert_alpha()
laser = pygame.transform.scale(laser, (int(0.12*GAME_WIDTH), int(0.10*GAME_HEIGHT))) # 12% of game_w and 10% of game_h
lasers = [] # empty array


# GAME LOOP
while not game_exit :

        dt = clock.tick(fps)/1000 # 1000ms = 1 sec
        #gives the amt of time passed since the previous frame

        current_time = pygame.time.get_ticks()

        for event in pygame.event.get(): 
                if event.type == pygame.QUIT:
                        game_exit = True #exits while loop

                if event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1 : # 1 means left mouse button
                                new_laser = Laser(laser, spaceship_rect)
                                lasers.append(new_laser)


        # SPACESHIP MOVEMENT    
        keys = pygame.key.get_pressed() #checks the current state of each key in keyboard
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and spaceship_rect.left >= GAME_LEFT:
                spaceship_rect.x -= speed*dt

        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and spaceship_rect.right <= GAME_RIGHT:
                spaceship_rect.x += speed*dt


        # SPAWN ROCKS
        if current_time - last_rock_spawn >= rock_spawn_delay:
                new_rock = Rock(rock, GAME_LEFT, GAME_RIGHT)
                rocks.append(new_rock)

                last_rock_spawn = current_time


        # DRAW OBJECTS/SPRITES 
        #screen.blit(image, (x,y)) draws an image on the screen
        screen.blit(bkg, (GAME_LEFT,0))
        screen.blit(spaceship, spaceship_rect) #Draws/copies the spaceship image onto the screen at the pos stored in spaceship_rect

        for r in rocks :
                r.update(dt)
                r.draw(screen)

                # Resets/Restarts the game loop
                if r.rect.bottom >= GAME_HEIGHT - 100 :
                        game_lost = True

        for l in lasers :
                l.update(dt)
                l.draw(screen)

        if game_lost == True :
                rocks.clear() #empties the array
                lasers.clear()
                
                spaceship_rect.centerx = (GAME_LEFT + GAME_RIGHT) // 2
                spaceship_rect.bottom = screen_h - 20
                
                last_rock_spawn = current_time

                game_lost = False

        pygame.display.flip() #refreshes the screen with all the updated blits in the current frame


pygame.quit()
sys.exit()