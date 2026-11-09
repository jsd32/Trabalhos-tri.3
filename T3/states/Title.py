import pygame
import modules
from classes import Button


class Title:
    def __init__(self, screen, gameStateManager):
        self.screen = screen
        self.gameStateManager = gameStateManager
        
    def run(self):
        # PRETTY-ING UP ============================
        self.screen.fill((34, 32, 52))
        self.screen.blit(pygame.image.load("img/flowers1.png"), (0, self.screen.get_height() - pygame.image.load("img/flowers1.png").get_height()))
        self.screen.blit(pygame.image.load("img/flowers2.png"), (self.screen.get_width() - pygame.image.load("img/flowers2.png").get_width(), 15 + self.screen.get_height() - pygame.image.load("img/flowers2.png").get_height()))

        start_btn = Button(self.screen, self.screen.get_width()/2 - pygame.image.load("img/BTN-play.png").get_width()*3/2, self.screen.get_height()/3 - pygame.image.load("img/BTN-play.png").get_height()*3/2, pygame.image.load("img/BTN-play.png"), 3)
        start_btn.draw()
        
        if start_btn.clicked:
            self.gameStateManager.set_state("shop")
