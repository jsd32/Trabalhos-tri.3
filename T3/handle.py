import pygame
import modules

def movement(screen, mc, cat):
    keys = pygame.key.get_pressed()
    if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and (mc.y < screen.get_height() - mc.sprite.get_height()) and (modules.check_collision(mc.y + 5, mc.x, mc.hitbox.width, mc.hitbox.height) == False) and (modules.check_collision(mc.y + 5, mc.x, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.y += 5
        mc.hitbox.y += 5
        
    if (keys[pygame.K_UP] or keys[pygame.K_w]) and (mc.y > 0) and (modules.check_collision(mc.y - 5, mc.x, mc.hitbox.width, mc.hitbox.height) == False) and (modules.check_collision(mc.y - 5, mc.x, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.y -= 5
        mc.hitbox.y -= 5
        
    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and (mc.x > 0) and (modules.check_collision(mc.y, mc.x - 5, mc.hitbox.width, mc.hitbox.height) == False) and (modules.check_collision(mc.y, mc.x - 5, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.x -= 5
        mc.hitbox.x -= 5
        
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and (mc.x < screen.get_width() - mc.sprite.get_width()) and (modules.check_collision(mc.y, mc.x + 5, mc.hitbox.width, mc.hitbox.height) == False) and (modules.check_collision(mc.y, mc.x + 5, mc.hitbox.width, mc.hitbox.height, cat.hitbox) == False):
        mc.x += 5
        mc.hitbox.x += 5




def event(event, mc, thing):
    if event.type == pygame.KEYUP:
                
        # --- • INTERACTING • ---
        if event.key == pygame.K_x:
            return "interacted"
                 
        # --- • MOVEMENT KEYS DEBUGGING • ---
        if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT or event.key == pygame.K_w or event.key == pygame.K_a or event.key == pygame.K_s or event.key == pygame.K_d:
            print("OMORI X: ", mc.x, " | OMORI Y: ", mc.y)
            
    # --- • QUITTING • ---
    if event.type == pygame.QUIT:
        return "quit"
