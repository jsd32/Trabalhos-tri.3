import pygame
import modules
from classes import Button
import sounds
import sprites


class Title:
    def __init__(self, screen, gameStateManager):
        self.screen = screen
        self.gameStateManager = gameStateManager
        self.start_btn = Button(self.screen, self.screen.get_width()/2 - pygame.image.load("img/BTN-play.png").get_width()*3/2, self.screen.get_height()/3 - pygame.image.load("img/BTN-play.png").get_height()*3/2, pygame.image.load("img/BTN-play.png"), 3)
        
    def run(self, events):
        # PRETTY-ING UP ============================
        self.screen.fill((34, 32, 52))
        self.screen.blit(sprites.flowers1,
            (0,
            self.screen.get_height() - sprites.flowers1.get_height()))
        self.screen.blit(sprites.flowers2,
            (self.screen.get_width() - sprites.flowers2.get_width(),
            self.screen.get_height() - sprites.flowers2.get_height() + 15))

        self.start_btn.draw()
        
        if self.start_btn.clicked:
            sounds.start_btn_sound()
            self.gameStateManager.set_state("shop")
