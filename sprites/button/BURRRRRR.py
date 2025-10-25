import pygame
from pygame.locals import *
STATE_IDLE = 'idle'
STATE_ARMED = 'armed'
STATE_DISARMED = 'disarmed'

class SimpleButton():
    def __init__(self, window, loc, up, down):
        self.window = window
        self.loc = loc
        self.surfaceUp = pygame.image.load(up)
        self.surfaceDown = pygame.image.load(down)
        self.rect = self.surfaceUp.get_rect()
        self.rect[0] = loc[0]
        self.rect[1] = loc[1]
        self.state = SimpleButton.STATE_IDLE

    def handleEvent(self, eventObj):
        if eventObj.type not in (MOUSEMOTION, MOUSEBUTTONUP,
                                 MOUSEBUTTONDOWN):
            return False
        eventPointInButtonRect = self.rect.collidepoint(eventObj.pos)

        if self.state == SimpleButton.STATE_IDLE:
            if eventObj.type == MOUSEBUTTONDOWN and eventPointInButtonRect:
                self.state = SimpleButton.STATE_ARMED


        elif self.state == SimpleButton.STATE_ARMED:
            if eventObj.type == MOUSEBUTTONUP and eventPointInButtonRect:
                self.state = SimpleButton.STATE_IDLE
                return True  # был щелчок!
        if eventObj.type == MOUSEMOTION and not eventPointInButtonRect:
            self.state = SimpleButton.STATE_DISARMED


