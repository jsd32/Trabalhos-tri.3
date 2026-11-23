import pygame
from GUI import GUI
import maps
import modules
import handle
import sprites
import entities
import MENUS
import sys

class Shop:
    def __init__(self, screen, gameStateManager):
        # SETUP ========================================================
        ''' -- screen -- '''
        self.screen = screen
        self.game_screen = pygame.Surface((int(self.screen.get_width() / 4 * 3), int(self.screen.get_height() / 4 * 3)))
        self.game_screen.fill((255, 255, 255))
        self.dialogue_box = pygame.Surface((self.game_screen.get_width(), self.screen.get_height()/4))
        self.dialogue_box.fill((34, 32, 52))
        self.gameStateManager = gameStateManager

        ''' -- variables -- '''
        self.counter_menu_open = False
        self.dialogue_text = None
        self.dialogue_until = 0
        self.start_time = pygame.time.get_ticks()
        self.last_update = pygame.time.get_ticks()

        ''' -- entities -- '''
        self.entities = entities.create_entity(self.game_screen, maps.shop)

        self.player = self.entities["player"]
        self.cat = self.entities["cat"]
        self.door = self.entities["door"]
        self.off_box = self.entities["off_box"]
        self.counter = self.entities["counter"]

        self.solid_objects = self.entities["solid_objects"]
        self.interactables = self.entities["interactables"]
        self.draw_objects = self.entities["draw_objects"]

        ''' -- customer -- '''
        tile_h, tile_w = modules.set_tile_size(self.game_screen, maps.shop)
        handle.create_customer(self, "thrifter", tile_h, tile_w)

        ''' -- creating other stuff -- '''
        self.GUI = GUI(self.game_screen)

    def run(self, events):
        # UPDATES =================================================================
        player = self.player

        modules.update_map(self.game_screen, maps.shop)

        if not self.counter_menu_open:

            handle.movement(self.game_screen, player, self.solid_objects)

            now = pygame.time.get_ticks()
            dt = min((now - self.last_update) / 1000, 0.05)
            self.last_update = now

            ''' -- customer -- '''
            self.customer.update(dt,self.game_screen,self.solid_objects,maps.shop,player)
            if self.customer.timed_out: handle.timed_out(self)


        # EVENT HANDLING ================================================================
        for event in events:

            if self.counter_menu_open:
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_ESCAPE:
                        self.counter_menu_open = False
                
                if handle.button_click(event, self.quit_btn, modules.game_screen_offset(self)):
                    print("GAME FINISHED VIA Counter Menu\n")
                    pygame.quit()
                    sys.exit()
                continue

            if handle.event(event, player) == "interacted": handle.interactions(self)

        # FINAL TOUCHES=================================================================
        ''' -- customer out -- '''
        if self.customer.state == "FINISHED": handle.delete_customer(self)

        ''' -- dialogue timer -- '''
        if self.dialogue_text is not None:
            if pygame.time.get_ticks() >= self.dialogue_until:
                self.dialogue_text = None
                player.set_sprite(sprites.p_idle)


        # BLITTING =======================================================================
        ''' -- screen -- '''
        self.game_screen.blit(player.sprite, (player.x, player.y))

        ''' -- objects and entities -- '''
        for obj in self.draw_objects:
            self.game_screen.blit(obj.sprite, (obj.x, obj.y))
        
        if player.holding is not None:
            modules.float_item(self.game_screen, player)

        ''' -- GUI -- '''
        if self.counter_menu_open: MENUS.draw_counter_menu(self, events)

        self.GUI.run(events, self.start_time, offset=(self.screen.get_width() // 2 - self.game_screen.get_width() // 2,0))
        self.screen.fill((34, 32, 52))

        self.screen.blit(self.game_screen,(self.screen.get_width()/2 - self.game_screen.get_width()/2, 0))
        pygame.draw.rect(self.screen,(168, 152, 147),(self.screen.get_width()/2 - self.game_screen.get_width()/2, 0, self.game_screen.get_width(), self.game_screen.get_height()),3)
        # ^^^ border ^^^

        ''' -- Dialogue -- '''
        self.dialogue_box.fill((34, 32, 52))
        if self.dialogue_text is not None:
            modules.c_print(self, self.dialogue_text)
        else:
            modules.c_print(self, "--• Press Z to interact •--------------------------------- (AWSD or arrow keys to move)", (70, 66, 102))

        self.screen.blit(self.dialogue_box,(self.screen.get_width()/2 - self.dialogue_box.get_width()/2, self.screen.get_height() - self.dialogue_box.get_height()))