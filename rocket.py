import pygame, pygame.locals

HEIGHT = 600
WIDTH = 600

screen = pygame.display.set_mode((500,500))

bg = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Rocket game/images/space.png")
bg = pygame.transform.scale(bg,(WIDTH-100,HEIGHT-100))
screen.blit(bg,(0,0))

rocket = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Rocket game/images/rocket.png")
rocket = pygame.transform.scale(rocket,(100,100))
screen.blit(rocket,(0,0))

pygame.display.update()

class Player():
   def __init__(self):
       self.image = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Rocket game/images/rocket.png")
       self.image = pygame.transform.scale(self.image,(100,100))
       self.rect = self.image.get_rect()

def update():
    
    
