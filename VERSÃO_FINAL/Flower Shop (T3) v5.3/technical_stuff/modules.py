import pygame

import design.maps as maps
import design.sprites as sprites
import backend.database as database
from backend.logging_config import logger

pygame.font.init()
main_font = (pygame.font.Font("img/other/pixel-font.otf", 23))
small_font = pygame.font.Font("img/other/pixel-font.otf", 18)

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

def renblit(screen, text, anti_alising, color, x, y, font=main_font, center_y=None):
    rendered_text = font.render(str(text), anti_alising, color)

    if center_y is not None:
        visible_rect = rendered_text.get_bounding_rect()
        y = center_y - visible_rect.centery

    screen.blit(rendered_text, (x, y))


# MAPS CONFIG ============================================================

def update_map(screen, tile_map = maps.shop):
    tile_size_i, tile_size_j = set_tile_size(screen, tile_map)
    for i in range(len(tile_map)):
        for j in range(len(tile_map[i])):
            if tile_map[i][j] == 1:
                pygame.draw.rect(screen, (51, 35, 26), (j * tile_size_j, i * tile_size_i, tile_size_j, tile_size_i))
                screen.blit(sprites.floor, (j * tile_size_j, i * tile_size_i))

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

def find_marker_run(tile_map, marker=4, length=3):
    positions = []

    for i, row in enumerate(tile_map):
        for j in range(len(row) - length + 1):

            if all(row[j + k] == marker for k in range(length)):
                positions.append((i, j))

    if len(positions) != 1:
        raise ValueError(
            f"Expected exactly one horizontal run of {length} "
            f"tiles with value {marker}, found {len(positions)}."
        )

    return positions[0]


# COLLISION CHECKS =======================================================

def check_collision(y, x, width, height, screen,
                    solid_objects=(), tile_map=maps.shop):

    hitbox = pygame.Rect(x, y, width, height)

    tile_height = screen.get_height() / len(tile_map)
    tile_width = screen.get_width() / len(tile_map[0])

    solid_tiles = {1, 2, 2.25, 2.75, 3}

    # MAP COLLISION
    for i in range(len(tile_map)):
        for j in range(len(tile_map[i])):

            if tile_map[i][j] in solid_tiles:

                tile_hitbox = pygame.Rect(
                    round(j * tile_width),
                    round(i * tile_height),
                    round(tile_width),
                    round(tile_height)
                )

                if hitbox.colliderect(tile_hitbox):
                    return True

    # OBJECT COLLISION
    for obj in solid_objects:
        if hitbox.colliderect(obj.hitbox):
            return True

    return False


# EXTRAS ====================================================================

def game_screen_offset(self):
    return (self.screen.get_width() // 2 - self.game_screen.get_width() // 2,0)

def load_cursor():
    cursor_surface = pygame.image.load("img/MOUSE.png")
    cursor_surface = pygame.transform.scale(cursor_surface, (25, 25))
    hotspot = (0, 0)  # Top-left corner as the hotspot
    
    # setup
    cursor = pygame.cursors.Cursor(hotspot, cursor_surface)
    pygame.mouse.set_cursor(cursor)


''' !!!!!! Call this when the fifth day is completed !!!!!!!!!!!!!!'''
def submit_final_score(self, player_name, final_score, difficulty="Not selected"):
        saved = database.save_score(player_name, final_score, difficulty)
        if not saved:
            logger.error("Final score could not be saved for %s.", player_name)
        return saved

# ITEM MANAGEMENT ==========================================================

def float_item(screen, player):

    item = player.holding

    if item is None:
        return

    item_rect = item.sprite.get_rect(
        midbottom=(
            player.hitbox.centerx,
            player.hitbox.top - 3
        )
    )

    screen.blit(item.sprite, item_rect)

def add2off(self):
    print("Player is currently holding item: ", self.player.holding.name, ", (", self.player.holding.quantity, " units)")

    self.dialogue_text = str("1 " + self.player.holding.name + " was put to sale.")
    self.player.holding.quantity -= 1
    self.GUI.OFF_quantity.text +=1

    print("Player is currently holding item: ", self.player.holding.name, ", (", self.player.holding.quantity, " units)")
    
    if self.player.holding.quantity <= 0:
        self.player.drop_item()
    self.dialogue_until = pygame.time.get_ticks() + 2000