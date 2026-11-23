import pygame
import modules
import sounds
import sprites

def movement(screen, mc, cat):
    keys = pygame.key.get_pressed()
    if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and (mc.y < screen.get_height() - mc.sprite.get_height()) and (modules.check_collision(mc.y + 5, mc.x, mc.hitbox.width, mc.hitbox.height, screen) == False) and (modules.check_collision(mc.y + 5, mc.x, mc.hitbox.width, mc.hitbox.height, screen, cat.hitbox) == False):
        mc.y += 5
        mc.hitbox.y += 5
        
    if (keys[pygame.K_UP] or keys[pygame.K_w]) and (mc.y > 0) and (modules.check_collision(mc.y - 5, mc.x, mc.hitbox.width, mc.hitbox.height, screen) == False) and (modules.check_collision(mc.y - 5, mc.x, mc.hitbox.width, mc.hitbox.height, screen, cat.hitbox) == False):
        mc.y -= 5
        mc.hitbox.y -= 5
        
    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and (mc.x > 0) and (modules.check_collision(mc.y, mc.x - 5, mc.hitbox.width, mc.hitbox.height, screen) == False) and (modules.check_collision(mc.y, mc.x - 5, mc.hitbox.width, mc.hitbox.height, screen, cat.hitbox) == False):
        mc.x -= 5
        mc.hitbox.x -= 5
        
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and (mc.x < screen.get_width() - mc.sprite.get_width()) and (modules.check_collision(mc.y, mc.x + 5, mc.hitbox.width, mc.hitbox.height, screen) == False) and (modules.check_collision(mc.y, mc.x + 5, mc.hitbox.width, mc.hitbox.height, screen, cat.hitbox) == False):
        mc.x += 5
        mc.hitbox.x += 5




def event(event, mc, thing = None):
    if event.type == pygame.KEYUP:
                
        # --- • INTERACTING • ---
        if event.key == pygame.K_x:
            return "interacted"
                 
        # --- • MOVEMENT KEYS DEBUGGING • ---
        if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT or event.key == pygame.K_w or event.key == pygame.K_a or event.key == pygame.K_s or event.key == pygame.K_d:
            print("PLAYER X: ", mc.x, " | PLAYER Y: ", mc.y)



def toggle_music(music_sli):
    if music_sli.clicked and not sounds.music_muted:
        pygame.mixer.music.pause()
        sprites.music_slider = sprites.off_slider
    elif music_sli.clicked and sounds.music_muted:
        pygame.mixer.music.unpause()
        sprites.music_slider = sprites.on_slider



def handle_button_click(event, button, offset=(0, 0)):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

        pos = (
            event.pos[0] - offset[0],
            event.pos[1] - offset[1]
        )

        if button.rect.collidepoint(pos):
            return True

    return False