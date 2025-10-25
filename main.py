import pygame
import os
import sys
import random
from sprites.Ball import *



pygame.init()
WIDTH = 640
HEIGHT = 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
FPS = 60
clock = pygame.time.Clock()
N_BALLS=3









ballGroup = pygame.sprite.Group()

for i in range(N_BALLS):
    ball = Ball(screen, WIDTH, HEIGHT)
    ballGroup.add(ball)
    ballGroup.update()

ingame=True
while ingame:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            for sprite in ballGroup:
                if sprite.rect.collidepoint(mouse_pos):
                    sprite.kill()
            if len(ballGroup) == 0:
                ingame = False
    ballGroup.update()
    screen.fill('pink')
    ballGroup.draw(screen)

    clock.tick(FPS)
    pygame.display.update()




