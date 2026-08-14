import pygame
import sys
import os

file_path = os.path.abspath(__file__) #Absolute path of main.py
dir_path = os.path.dirname(file_path) #Directory path of main.py

#Initializing/Loading pygame module
pygame.init() 

# SETTING GAME WINDOW
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
screen_w, screen_h = screen.get_size()
pygame.display.set_caption("Space Shooter")
fps = 200
clock = pygame.time.Clock() #Measures how much time has passed between frames (in ms)



# BACKGROUND/GAME SCREEN
GAME_WIDTH = 600
GAME_HEIGHT = 1080
GAME_LEFT = (screen_w - GAME_WIDTH)//2 # (1920-600)//2,  // gives int, / gives float
GAME_RIGHT = GAME_LEFT + GAME_WIDTH # 660+600

bkg_path = os.path.join(dir_path, "assets", "space_bkg.png")
bkg = pygame.image.load(bkg_path).convert_alpha()
bkg = pygame.transform.scale(bkg, (GAME_WIDTH, GAME_HEIGHT)) #scales the bkg image to 600x1080 resolution


game_exit = False

# SPACESHIP
spaceship_path = os.path.join(dir_path, "assets", "spaceship.png")
spaceship = pygame.image.load(spaceship_path).convert_alpha() #convert_alpha() keeps image transparency

#get_rect() adds a rectangle around our sprite holding its dimensions and position
spaceship_rect = spaceship.get_rect() 

#Setting positions
spaceship_rect.centerx = (GAME_LEFT+GAME_RIGHT)//2 #places spaceship at the centre of game screen, centrex controls horizontal center
spaceship_rect.bottom = screen_h - 20

speed = 400


# GAME LOOP
while not game_exit :

    dt = clock.tick(fps)/1000 # 1000ms = 1 sec
    #gives the amt of time passed since the previous frame

    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:
            game_exit = True #exits while loop

    keys = pygame.key.get_pressed() #checks the current state of each key in keyboard
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and spaceship_rect.left >= GAME_LEFT:
            spaceship_rect.x -= speed*dt

    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and spaceship_rect.right <= GAME_RIGHT:
            spaceship_rect.x += speed*dt

    #screen.blit(image, (x,y)) draws an image on the screen
    screen.blit(bkg, (GAME_LEFT,0))
    screen.blit(spaceship, spaceship_rect) #Draws/copies the spaceship image onto the screen at the pos stored in spaceship_rect

    pygame.display.flip() #refreshes the screen with all the updated blits in the current frame


pygame.quit()
sys.exit()