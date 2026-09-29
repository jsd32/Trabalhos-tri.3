# IMPORTS AND STUFF ====================================================
import pygame
import modules
import sprites
from modules import MC, Character

pygame.init()

# INITIAL SETUP ==============================================
screen = pygame.display.set_mode((640, 512))
running = True

screen_x_mid = screen.get_width() / 2
screen_y_mid = screen.get_height() / 2
main_font = pygame.font.Font(None, 30)

text_oom = None

# --- • SPRITE LOADING • ---
om_sprite = sprites.om_sprite
cat_sprite = sprites.cat_sprite


# --- • CHARACTER CREATION • ---
omori = MC("Omori", om_sprite, 6, 7)
cat = Character("cat", cat_sprite, 4, 5)

char = omori

# --- • specific modules • ---
def c_print_oom (text, color=(0, 0, 0)):
    modules.c_print_OOM(screen, text, main_font, screen_x_mid, screen_y_mid, char, color)
    
def c_print (text, font = main_font, x = screen_x_mid, y = screen_y_mid, color = (0, 0, 0)):
    modules.c_print(screen, text, font, x, y, color)


# SCREEN LOOP ==============================================
while running:
    
    screen.fill((255, 255, 255))
    modules.update_map(screen, modules.tile_map_1, 64)
    
    if (text_oom != None):
        c_print_oom(text_oom, (237, 198, 173))
    
    screen.blit(omori.sprite, (omori.x, omori.y))
    screen.blit(cat.sprite, (cat.x, cat.y))
    

# EVENT DEALING =============================================
    interactable = cat #SEE HOW TO GENERALIZE THIS!!!
    modules.handle_movement(screen, omori, interactable)

    for event in pygame.event.get():
        if modules.handle_event(event, omori, cat) == "quit":
            running = False
        elif modules.handle_event(event, omori, cat) == "interacted":
            if (text_oom == None):
                text_oom = "I've interacted :3"
                modules.c_print_INTER(text_oom, (237, 198, 173))
            else:
                text_oom = None
        

# FINISHING PIECES ==========================================
    
    pygame.display.flip() #actually displays stuff
    pygame.time.Clock().tick(60) #FPS limiter
    
pygame.quit()
