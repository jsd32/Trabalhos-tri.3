import pygame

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
    


# CLASSES =====================================================================

class Character: # self explanatory
    def __init__(self, name, sprite, x, y):
        self.name = name
        self.sprite = sprite
        self.x = x * 64 - sprite.get_width() / 2
        self.y = y * 64 - sprite.get_height() / 2
        self.hitbox = pygame.Rect(self.x, self.y, self.sprite.get_width(), self.sprite.get_height())
        self.hitbox_border = pygame.draw.rect(self.sprite, (255, 0, 0), (0, 0, self.sprite.get_width(), self.sprite.get_height()), 1)
        # ↑ un-comment to turn on hitboxes ↑
    
class MC(Character):
    def __init__(self, name, sprite, x, y):
        super().__init__(name, sprite, x, y)
        self.hitbox.x = self.x
        self.hitbox.y = self.y
        
    def is_beside_of(self, other_character):
        my = self.hitbox
        other = other_character.hitbox

        if abs(my.left - other.right) <= 5:
            return True

        if abs(my.right - other.left) <= 5:
            return True

        if abs(my.top - other.bottom) <= 5:
            return True

        if abs(my.bottom - other.top) <= 5:
            return True

        return False


# MAPS CONFIG ============================================================
        
tile_map_1 = [
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,2,2],
    [1,1,1,0,0,0,0,0,0,0],
    [0,0,1,0,0,0,0,0,2,2],
    [0,0,1,0,0,0,0,0,0,0],
    [0,0,1,0,0,0,0,0,2,2],
    [0,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0]
]

def update_map(screen, tile_map_1, tile_size):
    for i in range(len(tile_map_1)):
        for j in range(len(tile_map_1[i])):
            if tile_map_1[i][j] != 0:
                pygame.draw.rect(screen, (51, 35, 26), (j * tile_size, i * tile_size, tile_size, tile_size))
            else:
                pygame.draw.rect(screen, (237, 198, 173), (j * tile_size, i * tile_size, tile_size, tile_size))


# COLLISION CHECKS =======================================================

def check_collision(y, x, width, height, other_hitbox=None):
    hitbox = pygame.Rect(x, y, width, height)
    for i in range(len(tile_map_1)):
        for j in range(len(tile_map_1[i])):
            if tile_map_1[i][j] != 0:
                tile_hitbox = pygame.Rect(j * 64, i * 64, 64, 64)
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
    

# MOVEMENT HANDLING =======================================================

def handle_movement(screen, mc, cat):
    keys = pygame.key.get_pressed()
    if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and (mc.y < screen.get_height() - mc.sprite.get_height()) and (check_collision(mc.y + 5, mc.x, mc.hitbox.width, mc.hitbox.height) == False) and (check_collision(mc.y + 5, mc.x, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.y += 5
        mc.hitbox.y += 5
        
    if (keys[pygame.K_UP] or keys[pygame.K_w]) and (mc.y > 0) and (check_collision(mc.y - 5, mc.x, mc.hitbox.width, mc.hitbox.height) == False) and (check_collision(mc.y - 5, mc.x, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.y -= 5
        mc.hitbox.y -= 5
        
    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and (mc.x > 0) and (check_collision(mc.y, mc.x - 5, mc.hitbox.width, mc.hitbox.height) == False) and (check_collision(mc.y, mc.x - 5, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.x -= 5
        mc.hitbox.x -= 5
        
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and (mc.x < screen.get_width() - mc.sprite.get_width()) and (check_collision(mc.y, mc.x + 5, mc.hitbox.width, mc.hitbox.height) == False) and (check_collision(mc.y, mc.x + 5, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.x += 5
        mc.hitbox.x += 5
        
# INTERACTIONS ==========================================================

def interact(mc, thing):
    if mc.is_beside_of(thing):
        print ("\n ---- Dialogue ----\n")
    else:
        print ("\nSorry, nothing to interact with here :(\n")
        
        
# EVENTS HANDLING ========================================================

def handle_event(event, mc, thing):
    if event.type == pygame.KEYUP:
                
        # --- • INTERACTING • ---
        if event.key == pygame.K_x:
            interact(mc, thing)
            return "interacted"
                
                 
        # --- • MOVEMENT KEYS DEBUGGING • ---
        if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT or event.key == pygame.K_w or event.key == pygame.K_a or event.key == pygame.K_s or event.key == pygame.K_d:
            print("OMORI X: ", mc.x, " | OMORI Y: ", mc.y)
            
    # --- • QUITTING • ---
    if event.type == pygame.QUIT:
        return "quit"
