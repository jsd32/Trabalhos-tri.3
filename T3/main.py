# IMPORTS AND STUFF =====================================
import pygame
import sys
import modules
import sprites
from classes import MC, Character
from states import Title
from states import Shop

FPS = 60
pygame.init()
pygame.font.init()
main_font = pygame.font.Font(None, 30)

# MAIN MANAGING GAME CLASS ==============================
class Game:
    def __init__(self):
        # --- • INITIAL SETUP • ---
        self.screen = pygame.display.set_mode((640, 512))
        self.clock = pygame.time.Clock()


        screen_x_mid = self.screen.get_width() / 2
        screen_y_mid = self.screen.get_height() / 2

        TEXT = None

        # --- • SPRITE LOADING • ---
        cat_sprite = sprites.cat_sprite


        # --- • CHARACTER CREATION • ---
        omori = MC("Omori", sprites.om_sprite, 0, 0)
        cat = Character("cat", cat_sprite, 4, 5)

        # --- • MANAGING STATES • ---
        self.gameStateManager = gameStateManager('title')
        self.title = Title.Title(self.screen, self.gameStateManager)
        self.shop = Shop.Shop(self.screen, self.gameStateManager, omori, cat, TEXT)
        self.states = {'title':self.title, 'shop':self.shop}

    # --- • specific modules • ---
    def c_print (self, text, font = main_font, x = 0, y = 0, color = (0, 0, 0)):
        modules.c_print(self.screen, text, font, x, y, color)

    # --- • RUNNING • ---
    def run(self):
        while True:
            # --- • QUITTING  • ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.states[self.gameStateManager.get_state()].run()

            pygame.display.update()
            self.clock.tick(FPS)
        

# GAME STATE MANAGER =============================================
class gameStateManager:
    def __init__(self, cur):
        self.cur = cur
    def get_state(self):
        return self.cur
    def set_state(self, state):
        self.cur = state

if __name__ == '__main__':
    game = Game()
    game.run()
