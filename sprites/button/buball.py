import pygame
import os
import sys
import random
from sprites.button.BURRRRRR import *
from sprites.ball import *
pygame.init()
WIDTH = 640
HEIGHT = 480
window = pygame.display.set_mode((WIDTH, HEIGHT))
FPS = 60
clock = pygame.time.Clock()



myFont = pygame.font.SysFont('Comic Sans MS', 30)
textSurface = myFont.render('Some text', True, (0, 0, 0))
window.blit(textSurface, (10, 10))
class SimpleText():



    def __init__(self, window, loc, value, textColor):
        pygame.font.init()
        self.window = window
        self.loc = loc
        self.font = pygame.font.SysFont(None, 30)
        self.textColor = textColor
        self.text = None
        self.setValue(value)

    def setValue(self, newText):
        if self.text == newText:
            return
        self.text = newText
        self.textSurface = self.font.render(self.text, True, self.textColor)

    def draw(self):
        self.window.blit(self.textSurface, self.loc)

countLabel = SimpleText(window, (160, 20),
                        'click: ',' WHITE')
countText = SimpleText(window, (400, 20), '', 'WHITE')

сounter = 0

# countLabel.draw()
# countText.draw()
# countText.setValue(str('counter'))

ballGroup = pygame.sprite.Group()


ball = Ball(window, WIDTH, HEIGHT)

restartButton = SimpleButton(window, (280, 60),
                                 r'../../assets/images/buttonUp.png',


                                r'../../assets/images/buttonDown.png')

counter=0
ingame=True
while ingame:



    сounter = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if ball.rect.collidepoint(mouse_pos):
                counter += 1
        if restartButton.handleEvent(event):
            counter = 0

    # restartButton = SimpleButton(window, (280, 60),
    #                              r'../../assets/images/buttonUp.png',
    #
    #
    #                             r'../../assets/images/buttonDown.png')

    window.fill('black')
    restartButton.draw()
    ball.draw()
    countLabel.draw()
    countText.draw()
    countText.setValue(str(counter))
    ball.update()
    pygame.display.update()