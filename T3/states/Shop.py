import pygame
from GUI import GUI
import maps
import modules
import handle
import main
import sprites

class Shop:
    def __init__(self, screen, gameStateManager, player, cat):
        self.screen = screen
        self.gameStateManager = gameStateManager
        self.player = player
        self.cat = cat

        # originals
        self.dialogue_text = None
        self.dialogue_until = 0
        self.game_screen = pygame.Surface((self.screen.get_width()/4*3, self.screen.get_height()/4*3))
        self.dialogue_box = pygame.Surface((self.game_screen.get_width(), self.screen.get_height()/4))
        self.game_screen.fill((255, 255, 255))
        self.dialogue_box.fill((34, 32, 52))
        
        self.GUI = GUI(self.game_screen)
        
    def run(self, events):
        player = self.player
        cat = self.cat

        modules.update_map(self.game_screen, maps.shop, main.tile_size)

        handle.movement(self.game_screen, player, cat)

        self.GUI.run()


        # EVENT HANDLING ================================================================
        for event in events:
            if handle.event(event, player) == "interacted":
                if player.is_beside_of(cat):
                    print("\n======== [INTERACTION] object: cat ========\n")
                    sprites.cur_player = sprites.p_inter
                    self.dialogue_text = "M-Meow...?"
                    self.dialogue_until = pygame.time.get_ticks() + 2000

        # DIALOGUE TIMER
        if self.dialogue_text is not None:
            if pygame.time.get_ticks() >= self.dialogue_until:
                self.dialogue_text = None
                sprites.cur_player = sprites.p_idle

        # BLITTING =======================================================================
        self.game_screen.blit(player.sprite, (player.x, player.y))
        self.game_screen.blit(cat.sprite, (cat.x, cat.y))

        # DRAW GAME SCREEN
        self.screen.fill((34, 32, 52))

        self.screen.blit(
            self.game_screen,
            (self.screen.get_width()/2 - self.game_screen.get_width()/2, 0)
        )
        pygame.draw.rect(self.screen,
            (168, 152, 147),
            (self.screen.get_width()/2 - self.game_screen.get_width()/2, 0, self.game_screen.get_width(), self.game_screen.get_height()),
            3  # Border thickness
        )

        self.dialogue_box.fill((34, 32, 52))

        # DRAW DIALOGUE
        if self.dialogue_text is not None:
            modules.c_print(self, self.dialogue_text)
        else:
            modules.c_print(self, "--• Press X to interact with the cat •------------- (AWSD or arrow keys to move)", (70, 66, 102))

        self.screen.blit(
            self.dialogue_box,
            (self.screen.get_width()/2 - self.dialogue_box.get_width()/2, self.screen.get_height() - self.dialogue_box.get_height()))
