import pygame
import random 

class Rock : 

    #Constructor 
    def __init__(self, rock_img, game_left, game_right): #self refers to object of the class w/c is passed automatically when func is called

        #Initialize
        self.image = rock_img
        self.rect = self.image.get_rect()

        #Position
        self.rect.x = random.randint(
            game_left,
            game_right - self.rect.width
        ) #randomizes x-coordinate of rock spawn between the game screen
        self.rect.y = 0 #remains zero since the rock should only spawn at top of the screen

        #Movement
        self.speed = random.randint(250,500) #so the speed varies for each rock

    def draw(self, screen) :
        screen.blit(self.image, self.rect)

    def update(self, dt) :
        self.rect.y += self.speed * dt

class Laser : 

    #Constructor 
    def __init__(self, laser_img, spaceship_rect): #self refers to object of the class w/c is passed automatically when func is called

        #Initialize
        self.image = laser_img
        self.rect = self.image.get_rect()

        #Position
        self.rect.midbottom = spaceship_rect.midtop

        #Movement
        self.speed = 350

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def update(self, dt) :
        self.rect.y -= self.speed*dt