import pygame
import random 

class Rock : 

    #Constructor 
    def __init__(self, rock_img, game_left, game_right): #self refers to object of the class w/c is passed automatically when func is called

        #Initialize
        self.image = rock_img
        self.rect = self.image.get_rect() 
        self.rect = self.rect.inflate(-35, -18) #decreases the rect size (width, height)

        #Position
        self.rect.x = random.randint(
            game_left,
            game_right - self.rect.width
        ) #randomizes x-coordinate of rock spawn between the game screen
        self.rect.y = -100 #remains -100 since the rock should only spawn at above top of the screen

        #Movement
        self.speed = random.randint(250,500) #so the speed varies for each rock

    def draw(self, screen) :
        image_rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, image_rect)

    def update(self, dt) :
        self.rect.y += self.speed * dt

class Laser : 

    #Constructor 
    def __init__(self, laser_img, spaceship_rect): #self refers to object of the class w/c is passed automatically when func is called

        #Initialize
        self.image = laser_img
        self.rect = self.image.get_rect()
        self.rect = self.rect.inflate(-40, -50) #the rect becomes smaller and the image stays the same

        #Position
        self.rect.midbottom = spaceship_rect.midtop

        #Movement
        self.speed = 350

    def draw(self, screen):
        image_rect = self.image.get_rect(center=self.rect.center) #so we create a bigger rect and align its center to smaller rect
        screen.blit(self.image, image_rect) #then we blit the image according to the bigger rect

    def update(self, dt) :
        self.rect.y -= self.speed*dt