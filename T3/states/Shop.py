import pygame
import maps
import modules
import handle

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
        modules.update_map(self.game_screen, maps.shop, 64/4*3)
        omori = self.omori
        cat = self.cat
        TEXT = self.TEXT
        
        if (TEXT != None):
            print(TEXT)

        self.game_screen.blit(omori.sprite, (omori.x, omori.y))
        self.game_screen.blit(cat.sprite, (cat.x, cat.y))
            
        
        # EVENT DEALING =============================================
        interactable = cat #SEE HOW TO GENERALIZE THIS!!!
        handle.movement(self.game_screen, omori, interactable)

        self.screen.fill((34, 32, 52))
        self.screen.blit(self.game_screen, (self.screen.get_width()/2 - self.game_screen.get_width()/2, 0))
    
        for event in pygame.event.get():
            if handle.event(event, omori, cat) == "interacted":
                if (TEXT == None):
                    TEXT = "Oii :3"
                    print(TEXT)
                    modules.write(self.screen, TEXT, pygame.font.SysFont("Arial", 30), (255, 255, 255), self.screen.get_width()/2 - self.game_screen.get_width()/2, self.game_screen.get_height() + 5)
                    pygame.time.wait(1000)
                    TEXT = None
            handle.event(event, omori, interactable)
