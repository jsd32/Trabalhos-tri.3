# IMPORTS AND STUFF =====================================
import pygame
import sys
import sounds
import sprites
from classes import MC, Character
from states import Title
from states import Shop
import modules


# INITIALIZING =========================================
pygame.init()
pygame.font.init()
pygame.mixer.init()

FPS = 60
tile_size = 48
main_font = pygame.font.Font(None, 30)

# MAIN GAME CLASS ==============================
class Game:
    def __init__(self):
        # --- • INITIAL SETUP • ---
        self.screen = pygame.display.set_mode((640, 512))
        pygame.display.set_caption("Flower Shop Game")
        pygame.display.set_icon(pygame.image.load("img/cat.png"))
        self.clock = pygame.time.Clock()

        # --- • SPRITE LOADING • ---
        cat_sprite = sprites.cat_sprite
        modules.load_cursor()


        # --- • CHARACTER CREATION • ---
        player = MC("player", sprites.p_sprite, 0, 0)
        cat = Character("cat", cat_sprite, 4, 5)

        # --- • MANAGING STATES • ---
        self.GameStateManager = GameStateManager('title')

        self.title = Title.Title(self.screen, self.GameStateManager)
        self.shop = Shop.Shop(self.screen, self.GameStateManager, player, cat)

        self.states = {'title':self.title, 'shop':self.shop}
        sounds.play_bg_music()

# RUNNING ==========================================
    def run(self):
        while True:

            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.states[self.GameStateManager.get_state()].run(events)

            pygame.display.update()
            self.clock.tick(FPS)
        

# GAME STATE MANAGER =============================================
class GameStateManager:
    def __init__(self, cur):
        self.cur = cur
    def get_state(self):
        return self.cur
    def set_state(self, state):
        self.cur = state

if __name__ == '__main__':
    game = Game()
    game.run()
