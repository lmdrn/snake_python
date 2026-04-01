import pygame
from pygame.locals import *

GAME_ON = True

pygame.init()

screen = pygame.display.set_mode((400,400))
screen.fill((23,107,34))
snake = pygame.draw.rect(screen, (121,212,133), (200, 200, 20, 20))
pygame.display.flip()
while GAME_ON :
    for event in pygame.event.get():
        if event.type == QUIT:
            GAME_ON = False
pygame.quit()