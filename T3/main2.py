# IMPORTS AND STUFF =====================================
import pygame
import sys
import modules
import sprites
from modules import MC, Character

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

        text_oom = None

        # --- • SPRITE LOADING • ---
        om_sprite = sprites.om_sprite
        cat_sprite = sprites.cat_sprite


        # --- • CHARACTER CREATION • ---
        omori = MC("Omori", om_sprite, 6, 7)
        cat = Character("cat", cat_sprite, 4, 5)

        char = omori

        # --- • MANAGING STATES • ---
        self.gameStateManager = gameStateManager('title')
        self.title = Title(self.screen, self.gameStateManager)
        self.shop = Shop(self.screen, self.gameStateManager, omori, cat, text_oom)
        self.states = {'title':self.title, 'shop':self.shop}

    # --- • specific modules • ---
    '''def c_print_oom (self, text, color=(0, 0, 0), char):
        modules.c_print_OOM(self.screen, text, main_font, self.screen.get_width() / 2, self.screen.get_height() / 2, char, color)
    '''

    def c_print (self, text, font = main_font, x = 0, y = 0, color = (0, 0, 0)):
        modules.c_print(self.screen, text, font, x, y, color)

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

class Title:
    def __init__(self, display, gameStateManager):
        self.display = display
        self.gameStateManager = gameStateManager
    def run(self):
        self.display.fill("blue")
        keys = pygame.key.get_pressed()
        if keys[pygame.K_e]:
            self.gameStateManager.set_state("shop")

class Shop:
    def __init__(self, screen, gameStateManager, omori, cat, text_oom):
        self.screen = screen
        self.gameStateManager = gameStateManager
        self.omori = omori
        self.cat = cat
        self.text_oom = text_oom
    def run(self):
        self.screen.fill((255, 255, 255))
        modules.update_map(self.screen, modules.tile_map_1, 64)
        omori = self.omori
        cat = self.cat
        text_oom = self.text_oom
        
        if (text_oom != None):
            self.c_print_oom(text_oom, (237, 198, 173))
        
        self.screen.blit(omori.sprite, (omori.x, omori.y))
        self.screen.blit(cat.sprite, (cat.x, cat.y))
            
        
        # EVENT DEALING =============================================
        interactable = cat #SEE HOW TO GENERALIZE THIS!!!
        modules.handle_movement(self.screen, omori, interactable)
    
        for event in pygame.event.get():
            if modules.handle_event(event, omori, cat) == "quit":
                running = False
            elif modules.handle_event(event, omori, cat) == "interacted":
                if (text_oom == None):
                    text_oom = "I've interacted :3"
                    modules.c_print_INTER(text_oom, (237, 198, 173))
                else:
                    text_oom = None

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
