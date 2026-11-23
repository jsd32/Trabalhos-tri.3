import pygame
from classes import Button
import sounds
import sprites
import handle
import sys
import modules

class Title:
    def __init__(self, screen, gameStateManager):
        self.screen = screen
        self.gameStateManager = gameStateManager

        hor_mid = self.screen.get_width()/2
        vert_height = self.screen.get_height()

        self.start_btn = Button(self.screen, hor_mid - sprites.start_btn.get_width()*3/2, vert_height/3 - sprites.start_btn.get_height()*3/2, sprites.start_btn, 3)
        self.quit_btn = Button(self.screen, hor_mid - sprites.quit_btn.get_width()*5/2, vert_height/3*2 - sprites.start_btn.get_height()*5/2, sprites.quit_btn, 5)
        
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
        self.quit_btn.draw()

        hint = modules.small_font.render("PRESS R TO VIEW RANKING", True, (230, 220, 220))
        self.screen.blit(hint, (self.screen.get_width() / 2 - hint.get_width() / 2, self.screen.get_height() - 42))

        for event in events:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                self.gameStateManager.set_state("ranking")
                return
            if handle.handle_button_click(event, self.start_btn):
                sounds.btn_sound()
                self.gameStateManager.set_state("shop")
                break
            elif handle.handle_button_click(event, self.quit_btn):
                sounds.btn_sound()
                pygame.quit()
                sys.exit()