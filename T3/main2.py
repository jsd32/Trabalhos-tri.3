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

        TEXT = None

        # --- • SPRITE LOADING • ---
        cat_sprite = sprites.cat_sprite


        # --- • CHARACTER CREATION • ---
        omori = MC("Omori", sprites.om_sprite, 0, 0)
        cat = Character("cat", cat_sprite, 4, 5)

        char = omori

        # --- • MANAGING STATES • ---
        self.gameStateManager = gameStateManager('title')
        self.title = Title(self.screen, self.gameStateManager)
        self.shop = Shop(self.screen, self.gameStateManager, omori, cat, TEXT)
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

class Button:
    def __init__(self, screen, x, y, image, scale):
        self.screen = screen

        width = image.get_width()
        height = image.get_height()

        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False
    def draw(self):
        #checking mouse position
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                return True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        #acc drawing it :>
        self.screen.blit(self.image, (self.rect.x, self.rect.y))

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

class Shop:
    def __init__(self, screen, gameStateManager, omori, cat, TEXT):
        self.screen = screen
        self.gameStateManager = gameStateManager
        self.omori = omori
        self.cat = cat
        self.TEXT = TEXT
        self.game_screen = pygame.Surface((self.screen.get_width()/4*3, self.screen.get_height()/4*3))
    def run(self):
        self.game_screen.fill((255, 255, 255))
        modules.update_map(self.game_screen, modules.tile_map_1, 64/4*3)
        omori = self.omori
        cat = self.cat
        TEXT = self.TEXT
        
        if (TEXT != None):
            print(TEXT)

        self.game_screen.blit(omori.sprite, (omori.x, omori.y))
        self.game_screen.blit(cat.sprite, (cat.x, cat.y))
            
        
        # EVENT DEALING =============================================
        interactable = cat #SEE HOW TO GENERALIZE THIS!!!
        modules.handle_movement(self.game_screen, omori, interactable)

        self.screen.fill((34, 32, 52))
        self.screen.blit(self.game_screen, (self.screen.get_width()/2 - self.game_screen.get_width()/2, 0))
    
        for event in pygame.event.get():
            if modules.handle_event(event, omori, cat) == "interacted":
                if (TEXT == None):
                    TEXT = "Oii :3"
                    print(TEXT)
                    modules.write(self.screen, TEXT, pygame.font.SysFont("Arial", 30), (255, 255, 255), self.screen.get_width()/2 - self.game_screen.get_width()/2, self.game_screen.get_height() + 5)
                    pygame.time.wait(1000)
                    TEXT = None
            modules.handle_event(event, omori, interactable)
        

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
