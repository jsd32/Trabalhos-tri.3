import pygame

import technical_stuff.modules as modules
import design.maps as maps
import design.sprites as sprites
from technical_stuff.classes import MC, Character, Thing, Flower


def create_entity(game_screen, tile_map=maps.shop):

    tile_height, tile_width = modules.set_tile_size(game_screen, tile_map)

    # CHARACTERS ===============================================================

    flower = Flower("Flower", 2, sprites.flower)

    player = MC("player", sprites.p_idle, 0, 0, flower)
    player.set_position(73, 82)

    # OBJECTS ==================================================================

    door = Thing("door", sprites.door, 1.5, 0.35, True)
    door.set_position(
        2 * tile_width + tile_width / 2,
        0.1 * tile_height + tile_height / 2
    )
    door.hitbox = pygame.Rect(
        round(2 * tile_width),
        round(tile_height + 1),
        round(tile_width),
        2
    )

    off_box = Thing("OFF_BOX", sprites.off_box, 1.5, 0.35, True)
    box_row, box_col = modules.find_marker_run(tile_map, 4, 3)

    box_width = round(tile_width * 3)
    box_height = round(tile_height)

    off_box.sprite = pygame.transform.scale(
        sprites.off_box,
        (box_width, box_height)
    )
    off_box.set_position(
        (box_col + 1.5) * tile_width,
        (box_row + 0.5) * tile_height
    )
    off_box.hitbox = pygame.Rect(
        round(box_col * tile_width),
        round(box_row * tile_height),
        box_width,
        box_height
    )

    counter = Thing("counter", sprites.counter, 1.5, 0.35, True)
    counter_row, counter_col = modules.find_marker_run(tile_map, 1, 3)

    counter_width = round(tile_width * 3)
    counter_height = round(tile_height)

    counter.sprite = pygame.transform.scale(
        sprites.counter,
        (counter_width, counter_height)
    )
    counter.set_position(
        (counter_col + 1.5) * tile_width,
        (counter_row + 0.5) * tile_height
    )
    counter.hitbox = pygame.Rect(
        round(counter_col * tile_width),
        round(counter_row * tile_height),
        counter_width,
        counter_height
    )

    # ENTITY REGISTRIES ========================================================

    solid_objects = [off_box, counter]

    interactables = [door, off_box]

    draw_objects = [door, off_box, counter]

    return {
        "player": player,
        "flower": flower,
        "door": door,
        "off_box": off_box,
        "counter": counter,
        "solid_objects": solid_objects,
        "interactables": interactables,
        "draw_objects": draw_objects
    }
