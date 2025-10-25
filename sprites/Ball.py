import pygame
import os
import sys
import random
class Ball (pygame.sprite.Sprite):
    def __init__(self, window, windowWidth, windowHeight):
        super().__init__()
        self.window = window
        self.windowWidth = windowWidth
        self.windowHeight = windowHeight
        self.image = pygame.image.load(r'assets/images/ball.png')
        self.rect = self.image.get_rect()

        self.maxWidth = windowWidth - self.rect.width
        self.maxHeight = windowHeight - self.rect.height
        self.rect.x = random.randrange(0, self.maxWidth)
        self.rect.y = random.randrange(0, self.maxHeight)
        speedsList = [-4, -3, -2, -1, 1, 2, 3, 4]

        self.xSpeed = random.choice(speedsList)
        self.ySpeed = random.choice(speedsList)

    def update(self):
        if self.rect.x < 0 or self.rect.x >= self.maxWidth:
            self.xSpeed = -self.xSpeed
        if self.rect.y < 0 or self.rect.y >= self.maxHeight:
            self.ySpeed = -self.ySpeed
            self.rect.x += self.xSpeed
            self.rect.y += self.ySpeed
    def draw(self):
        self.window.blit(self.image, self.rect)
