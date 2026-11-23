import pygame
from GUI import GUI
import maps
import modules
import handle
import sprites
from classes import Thing
import MENUS

class Shop:
    def __init__(self, screen, gameStateManager, player, cat):
        self.screen = screen
        self.gameStateManager = gameStateManager
        self.player = player
        self.cat = cat

        # originals
        self.counter_menu_open = False
        self.player.set_position(73, 82)
        self.door = Thing("door", sprites.door, 1.5, 0.35, True)
        self.off_box = Thing("OFF_BOX", sprites.off_box, 1.5, 0.35, True)
        self.counter = Thing("counter", sprites.counter, 1.5, 0.35, True)  
        self.dialogue_text = None
        self.dialogue_until = 0
        self.game_screen = pygame.Surface((self.screen.get_width()/4*3, self.screen.get_height()/4*3))

        tile_height, tile_width = modules.set_tile_size(self.game_screen, maps.shop)

        
        # POSITION ADJUSTMENTS ========================================================

        # CAT
        self.cat.set_position(
            4 * tile_width + tile_width / 2,
            5 * tile_height + tile_height / 2
        )

        # DOOR
        self.door.set_position(
            2 * tile_width + tile_width / 2,
            0.1 * tile_height + tile_height / 2
        )

        self.door.hitbox = pygame.Rect(
            round(2 * tile_width),
            round(tile_height + 1),
            round(tile_width),
            2
        )

        # OFF BOX
        box_row, box_col = modules.find_marker_run(maps.shop, 4, 3)

        box_width = round(tile_width * 3)
        box_height = round(tile_height)

        self.off_box.sprite = pygame.transform.scale(
            sprites.off_box,
            (box_width, box_height)
        )

        self.off_box.set_position(
            (box_col + 1.5) * tile_width,
            (box_row + 0.5) * tile_height
        )

        self.off_box.hitbox = pygame.Rect(
            round(box_col * tile_width),
            round(box_row * tile_height),
            box_width,
            box_height
        )

        # COUNTER
        coun_row, coun_col = modules.find_marker_run(maps.shop, 1, 3)

        coun_width = round(tile_width * 3)
        coun_height = round(tile_height)
        
        self.counter.sprite = pygame.transform.scale(
            sprites.counter,
            (coun_width, coun_height)
        )

        self.counter.set_position(
            (coun_col + 1.5) * tile_width,
            (coun_row + 0.5) * tile_height
        )

        self.counter.hitbox = pygame.Rect(
            round(coun_col * tile_width),
            round(coun_row * tile_height),
            coun_width,
            coun_height
        )

        # OBJECT REGISTRIES ===========================================================

        self.solid_objects = [
            self.cat,
            self.off_box,
            self.counter
        ]

        self.interactables = [
            self.cat,
            self.door,
            self.off_box,
            self.counter
        ]

        self.draw_objects = [
            self.cat,
            self.door,
            self.off_box,
            self.counter
        ]


        self.dialogue_box = pygame.Surface((self.game_screen.get_width(), self.screen.get_height()/4))
        self.game_screen.fill((255, 255, 255))
        self.dialogue_box.fill((34, 32, 52))
        
        self.GUI = GUI(self.game_screen)
        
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

        if self.counter_menu_open:
            MENUS.draw_counter_menu(self)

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
            modules.c_print(self, "--• Press Z to interact •--------------------------------- (AWSD or arrow keys to move)", (70, 66, 102))

        self.screen.blit(
            self.dialogue_box,
            (self.screen.get_width()/2 - self.dialogue_box.get_width()/2, self.screen.get_height() - self.dialogue_box.get_height()))