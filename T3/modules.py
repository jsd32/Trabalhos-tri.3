import pygame

import main
import maps
import sprites


main_font = (pygame.font.Font("img/other/pixel-font.otf", 23))

# CUSTOM PRINTS ================================================================

def c_print(self, text, color=(255, 255, 255), font=main_font):
    box = self.dialogue_box

    margin_x = 0
    margin_y = 5
    max_width = box.get_width() - margin_x * 2

    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + " " + word if current_line else word

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    line_height = font.get_linesize()
    max_lines = (box.get_height() - margin_y * 2) // line_height

    for i, line in enumerate(lines[:max_lines]):
        rendered_text = font.render(line, True, color)
        box.blit(rendered_text, (margin_x, margin_y + i * line_height))


# MAPS CONFIG ============================================================

def update_map(screen, tile_map = maps.shop):
    tile_size_i, tile_size_j = set_tile_size(screen, tile_map)
    for i in range(len(tile_map)):
        for j in range(len(tile_map[i])):
            if tile_map[i][j] == 1:
                pygame.draw.rect(screen, (51, 35, 26), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(sprites.table, (j * tile_size_j, i * tile_size_i))

            elif tile_map[i][j] == 0:
                pygame.draw.rect(screen, (168, 152, 147), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(sprites.floor, (j * tile_size_j, i * tile_size_i))

            elif tile_map[i][j] == 2:
                pygame.draw.rect(screen, (168, 152, 147), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(sprites.wall_shad, (j * tile_size_j, i * tile_size_i))

            elif tile_map[i][j] == 2.25:
                pygame.draw.rect(screen, (168, 152, 147), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(sprites.wall_cor, (j * tile_size_j, i * tile_size_i))

            elif tile_map[i][j] == 2.75:
                pygame.draw.rect(screen, (168, 152, 147), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(pygame.transform.flip(sprites.wall_cor, True, False), (j * tile_size_j, i * tile_size_i))

            elif tile_map[i][j] == 3:
                pygame.draw.rect(screen, (168, 152, 147), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(sprites.wall, (j * tile_size_j, i * tile_size_i))

            elif tile_map[i][j] == 4:
                pygame.draw.rect(screen, (168, 152, 147), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(sprites.floor, (j * tile_size_j, i * tile_size_i))


def set_tile_size(screen, tile_map):
    n_rows = len(tile_map)
    n_cols = len(tile_map[0])

    tile_size_i = screen.get_height() / n_rows
    tile_size_j = screen.get_width() / n_cols

    return tile_size_i, tile_size_j


# COLLISION CHECKS =======================================================


def check_collision(y, x, width, height, screen, other_hitbox=None, tile_map=maps.shop):
    hitbox = pygame.Rect(x, y, width, height)

    tile_height = screen.get_height() / len(tile_map)
    tile_width = screen.get_width() / len(tile_map[0])

    for i in range(len(tile_map)):
        for j in range(len(tile_map[i])):
            if tile_map[i][j] != 0:

                tile_hitbox = pygame.Rect(
                    j * tile_width,
                    i * tile_height,
                    tile_width,
                    tile_height
                )

                if hitbox.colliderect(tile_hitbox):
                    return True

    if other_hitbox is not None and hitbox.colliderect(other_hitbox):
        return True

    return False

def is_in(one, other):
    if one.hitbox.colliderect(other.hitbox):
        return True
    else:
        return False

# EXTRAS ====================================================================

def load_cursor():
    cursor_surface = pygame.image.load("img/MOUSE.png")
    cursor_surface = pygame.transform.scale(cursor_surface, (25, 25))
    hotspot = (0, 0)  # Top-left corner as the hotspot
    
    # setup
    cursor = pygame.cursors.Cursor(hotspot, cursor_surface)
    pygame.mouse.set_cursor(cursor)