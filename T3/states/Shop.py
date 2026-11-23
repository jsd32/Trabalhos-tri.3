import pygame
from GUI import GUI
import maps
import modules
import handle
import sprites
from classes import Thing

class Shop:
    def __init__(self, screen, gameStateManager, player, cat):
        self.screen = screen
        self.gameStateManager = gameStateManager
        self.player = player
        self.cat = cat

        # originals
        self.player.set_position(73, 82)
        self.door = Thing("door", sprites.door, 1.5, 0.35, True)    
        self.off_box = Thing("OFF_BOX", sprites.off_box, 1.5, 0.35, True)    
        self.dialogue_text = None
        self.dialogue_until = 0
        self.game_screen = pygame.Surface((self.screen.get_width()/4*3, self.screen.get_height()/4*3))

        tile_height, tile_width = modules.set_tile_size(self.game_screen, maps.shop)

        # POSITION ADJUSTMENTS ========================================================
        self.cat.set_position(
            4 * tile_width + tile_width / 2,
            5 * tile_height + tile_height / 2
        )

        self.door.set_position(
            2 * tile_width + tile_width / 2,
            0.1 * tile_height + tile_height / 2
        )

        self.door.hitbox = pygame.Rect(
            3 * tile_width,
            tile_height + 1,
            tile_width,
            2
        )

        self.off_box.set_position(
            9 * tile_width + tile_width / 2,
            3 * tile_height + tile_height / 2
        )

        self.off_box.hitbox = pygame.Rect(
            3 * tile_width,
            tile_height + 1,
            tile_width + 1,
            2
        )

        self.dialogue_box = pygame.Surface((self.game_screen.get_width(), self.screen.get_height()/4))
        self.game_screen.fill((255, 255, 255))
        self.dialogue_box.fill((34, 32, 52))
        
        self.GUI = GUI(self.game_screen)
        
    def run(self, events):
        player = self.player
        cat = self.cat
        door = self.door
        off_box = self.off_box

        modules.update_map(self.game_screen, maps.shop)

        handle.movement(self.game_screen, player, cat)


        # EVENT HANDLING ================================================================
        for event in events:
            if handle.event(event, player) == "interacted":
                if player.is_beside_of(cat):
                    print("\n======== [INTERACTION] object: cat ========\n")
                    sprites.cur_player = sprites.p_inter
                    self.dialogue_text = "M-Meow...?"
                    self.dialogue_until = pygame.time.get_ticks() + 2000
                if player.is_beside_of(door):
                    print("\n======== [INTERACTION] object: door ========\n")
                if player.is_beside_of(off_box):
                    print("\n======== [INTERACTION] object: off_box ========\n")

        # DIALOGUE TIMER
        if self.dialogue_text is not None:
            if pygame.time.get_ticks() >= self.dialogue_until:
                self.dialogue_text = None
                sprites.cur_player = sprites.p_idle

        # BLITTING =======================================================================
        self.game_screen.blit(player.sprite, (player.x, player.y))
        self.game_screen.blit(cat.sprite, (cat.x, cat.y))
        self.game_screen.blit(door.sprite, (door.x, door.y))
        self.game_screen.blit(off_box.sprite, (off_box.x, off_box.y))

        self.GUI.run(events, offset=(self.screen.get_width() // 2 - self.game_screen.get_width() // 2,0))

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