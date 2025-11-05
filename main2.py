import pygame
import os
import sys
import random
from sprites.button.BURRRRRR import *

pygame.init()
WIDTH = 400
HEIGHT = 100
screen = pygame.display.set_mode((WIDTH, HEIGHT))
FPS = 60
clock = pygame.time.Clock()
color='blue'





ingame=True
while ingame:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    button = SimpleButton(screen, (150, 30), r'assets/images/buttonUp.png',r'assets/images/buttonDown.png')
    if button.handleEvent(event):
        print('Кнопка была нажата')

    screen.fill('purple')
    button.draw()
    clock.tick(FPS)
    pygame.display.update()


