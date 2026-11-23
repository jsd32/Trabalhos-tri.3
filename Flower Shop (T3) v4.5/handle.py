import pygame
import modules
import sounds
import sprites
import random
from customer import Customer


def movement(screen, mc, solid_objects):
    keys = pygame.key.get_pressed()

    def can_move(x, y):
        return (
            0 <= x and
            x + mc.hitbox.width <= screen.get_width() and
            0 <= y and
            y + mc.hitbox.height <= screen.get_height() and
            not modules.check_collision(y, x,mc.hitbox.width,mc.hitbox.height,screen,solid_objects)
        )

    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        if can_move(mc.x, mc.y + 5):
            mc.y += 5
            mc.hitbox.y += 5

    if keys[pygame.K_UP] or keys[pygame.K_w]:
        if can_move(mc.x, mc.y - 5):
            mc.y -= 5
            mc.hitbox.y -= 5

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        if can_move(mc.x - 5, mc.y):
            mc.x -= 5
            mc.hitbox.x -= 5

    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        if can_move(mc.x + 5, mc.y):
            mc.x += 5
            mc.hitbox.x += 5


def event(event, mc):
    if event.type == pygame.KEYUP:
                
        # --- • INTERACTING • ---
        if event.key == pygame.K_z:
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



def button_click(event, button, offset=(0, 0)):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        pos = (event.pos[0] - offset[0], event.pos[1] - offset[1])
        if button.rect.collidepoint(pos):
            return True
    return False



# NPC lifecycle and pathfinding live in npc_manager.py.

# INTERACTIONS ===============================================================================================

def interactions (self):
    for obj in self.interactables:
        if self.player.is_beside_of(obj):
            print(f"\n======== [INTERACTION] object: {obj.name} ========\n")

            if obj == self.cat:
                self.player.set_sprite(sprites.p_inter)
                self.dialogue_text = "Meow...?"
                self.dialogue_until = pygame.time.get_ticks() + 2000

            elif obj == self.door:
                self.player.set_sprite(sprites.p_inter)
                self.dialogue_text = "It's locked."
                self.dialogue_until = pygame.time.get_ticks() + 2000
            
            elif obj == self.off_box:
                if self.player.is_holding("flower"):
                    modules.add2off(self)
                else:
                    self.dialogue_text = "You do need to put something on sale."
                    self.dialogue_until = pygame.time.get_ticks() + 2000

            elif obj == self.counter:
                self.counter_menu_open = True

            elif isinstance(obj, Customer):
                self.npc_manager.interact(obj)