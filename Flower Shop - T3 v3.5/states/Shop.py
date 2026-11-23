import pygame
from GUI import GUI
import maps
import modules
import handle
import sprites
import entities
import MENUS
import sys
import database
from logging_config import logger

class Shop:
    def __init__(self, screen, gameStateManager):
        self.screen = screen
        self.gameStateManager = gameStateManager

        self.counter_menu_open = False
        self.dialogue_text = None
        self.dialogue_until = 0

        self.game_screen = pygame.Surface((
            int(self.screen.get_width() / 4 * 3),
            int(self.screen.get_height() / 4 * 3)
        ))

        self.entities = entities.create_entity(
            self.game_screen,
            maps.shop
        )

        self.player = self.entities["player"]
        self.cat = self.entities["cat"]
        self.door = self.entities["door"]
        self.off_box = self.entities["off_box"]
        self.counter = self.entities["counter"]

        self.solid_objects = self.entities["solid_objects"]
        self.interactables = self.entities["interactables"]
        self.draw_objects = self.entities["draw_objects"]

        self.dialogue_box = pygame.Surface((self.game_screen.get_width(), self.screen.get_height()/4))
        self.game_screen.fill((255, 255, 255))
        self.dialogue_box.fill((34, 32, 52))

        self.start_time = pygame.time.get_ticks()
        
        self.GUI = GUI(self.game_screen)
        
    def submit_final_score(self, player_name, final_score, difficulty="Not selected"):
        """Call this when the fifth day is completed."""
        saved = database.save_score(player_name, final_score, difficulty)
        if not saved:
            logger.error("Final score could not be saved for %s.", player_name)
        return saved

    def run(self, events):
        player = self.player
        cat = self.cat
        door = self.door
        off_box = self.off_box
        counter = self.counter

        modules.update_map(self.game_screen, maps.shop)

        if not self.counter_menu_open:
            handle.movement(self.game_screen, player, self.solid_objects)


        # EVENT HANDLING ================================================================
        for event in events:

            if self.counter_menu_open:
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_ESCAPE:
                        self.counter_menu_open = False
                
                offset = (self.screen.get_width() // 2 - self.game_screen.get_width() // 2,0)
                if handle.handle_button_click(event, self.quit_btn, offset):
                    print("GAME FINISHED VIA Quit Button\n")
                    pygame.quit()
                    sys.exit()
                continue

            if handle.event(event, player) == "interacted":
                for obj in self.interactables:
                    if player.is_beside_of(obj):
                        print(f"\n======== [INTERACTION] object: {obj.name} ========\n")
                        if obj == cat:
                            player.set_sprite(sprites.p_inter)
                            self.dialogue_text = "M-Meow...?"
                            self.dialogue_until = pygame.time.get_ticks() + 2000

                        elif obj == door:
                            player.set_sprite(sprites.p_inter)
                            self.dialogue_text = "It's locked."
                            self.dialogue_until = pygame.time.get_ticks() + 2000
                        
                        elif obj == off_box:
                            if player.is_holding("flower"):
                                self.dialogue_text = "I'm sold! :D"
                                self.dialogue_until = pygame.time.get_ticks() + 2000
                                print(player.holding.name)
                                print(player.holding.quantity)
                                print(player.holding.item_type)
                            else:
                                self.dialogue_text = "You do need to put something on sale."
                                self.dialogue_until = pygame.time.get_ticks() + 2000

                        elif obj == counter:
                            self.counter_menu_open = True

        # DIALOGUE TIMER
        if self.dialogue_text is not None:
            if pygame.time.get_ticks() >= self.dialogue_until:
                self.dialogue_text = None
                player.set_sprite(sprites.p_idle)

        # BLITTING =======================================================================
        self.game_screen.blit(player.sprite, (player.x, player.y))

        for obj in self.draw_objects:
            self.game_screen.blit(obj.sprite, (obj.x, obj.y))
        
        if player.holding is not None:
            modules.float_item(self.game_screen, player)

        if self.counter_menu_open:
            MENUS.draw_counter_menu(self, events)

        self.GUI.run(events, self.start_time, offset=(self.screen.get_width() // 2 - self.game_screen.get_width() // 2,0))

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
            modules.c_print(self, "--• Press Z to interact •--------------------------------- (AWSD or arrow keys to move)", (70, 66, 102))

        self.screen.blit(
            self.dialogue_box,
            (self.screen.get_width()/2 - self.dialogue_box.get_width()/2, self.screen.get_height() - self.dialogue_box.get_height()))