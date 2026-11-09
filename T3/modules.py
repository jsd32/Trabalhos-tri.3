import pygame

import maps
import sprites

# CUSTOM PRINTS ================================================================

def c_print (screen, text, font, x, y, color): #Making prints simpler
    screen.blit(font.render(text, True, color),(x, y))
    
def c_print_OOM (screen, text, font, x_mid, y_mid, char, color): #Simple prints ABOVE CENTERED CHARACTER
    x = char.hitbox.x + char.sprite.get_width() / 2 - font.size (text)[0] / 2
    y = char.hitbox.y - 25
    screen.blit(font.render(text, True, color, (143, 98, 69)),(x, y))

def c_print_INTER (screen, text, font, x_mid, y_mid, char, color): #Simple prints FOR INTERACTIONS
    x = char.hitbox.x + char.sprite.get_width() / 2 - font.size (text)[0] / 2
    y = screen.get_height() - 5 - font.size (text)[1]
    screen.blit(font.render(text, True, color, (143, 98, 69)),(x, y))


# MAPS CONFIG ============================================================

def update_map(screen, tile_map = maps.shop, tile_size = 48):
    for i in range(len(tile_map)):
        for j in range(len(tile_map[i])):
            if tile_map[i][j] != 0:
                pygame.draw.rect(screen, (51, 35, 26), (j * tile_size, i * tile_size, tile_size, tile_size))
                screen.blit(sprites.table, (j * tile_size, i * tile_size))
            else:
                pygame.draw.rect(screen, (45, 84, 56), (j * tile_size, i * tile_size, tile_size, tile_size))
                screen.blit(sprites.floor, (j * tile_size, i * tile_size))


# COLLISION CHECKS =======================================================

def check_collision(y, x, width, height, other_hitbox=None, tile_map = maps.shop):
    hitbox = pygame.Rect(x, y, width, height)
    for i in range(len(tile_map)):
        for j in range(len(tile_map[i])):
            if tile_map[i][j] != 0:
                tile_hitbox = pygame.Rect(j * 64/4*3, i * 64/4*3, 64/4*3, 64/4*3)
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
        
        
# EVENTS HANDLING ========================================================

def write(screen, text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))
