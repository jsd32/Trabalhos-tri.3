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



# NPC MANAGEMENT ==========================================================

commissions = ["Aramilla"]
    
def tile_center(row, col, tile_w, tile_h):
    return (col * tile_w + tile_w / 2, row * tile_h + tile_h / 2)

def create_customer(self, type, tile_h, tile_w):
    
    if type == "commissioner":
        
        route = [
            tile_center(8, 11, tile_w, tile_h),
            tile_center(8, 10, tile_w, tile_h),
            tile_center(7, 10, tile_w, tile_h),
            tile_center(5, 10, tile_w, tile_h),
            tile_center(4, 10, tile_w, tile_h),
            tile_center(4, 9, tile_w, tile_h)
        ]

        order_name = commissions[random.randint(0, len(commissions)-1)]
        order_quantity = 1  #random.randint(1,5)
        patience = 20000
        sprite = sprites.p_idle   # Temporary placeholder
        speed = 90
        reward = 10

    elif type == "thrifter":
                
        route = [
            tile_center(8, 11, tile_w, tile_h),
            tile_center(8, 5, tile_w, tile_h),
            tile_center(7, 5, tile_w, tile_h)
        ]

        order_name = None
        order_quantity = 1  #random.randint(1,5)
        patience = 20000
        sprite = sprites.p_inter   # Temporary placeholder
        speed = 90
        reward = 5



    self.customer = Customer(sprite, type, route, order_name, order_quantity, patience, reward, speed)

    self.solid_objects.append(self.customer)
    self.interactables.append(self.customer)
    self.draw_objects.append(self.customer)

def delete_customer(self):
    if self.customer in self.solid_objects:
        self.solid_objects.remove(self.customer)

    if self.customer in self.interactables:
        self.interactables.remove(self.customer)

    if self.customer in self.draw_objects:
        self.draw_objects.remove(self.customer)

def timed_out(self):
    if self.customer.type == "commissioner":
        self.dialogue_text = "Hmph! Bitch >:("
        self.dialogue_until = pygame.time.get_ticks() + 2500
    elif self.customer.type == "thrifter":
        self.dialogue_text = "Hope they like the flowers I bought ^^"
        self.dialogue_until = pygame.time.get_ticks() + 2500
        self.GUI.MONEY.text += self.customer.reward
        self.GUI.OFF_quantity.text -= self.customer.order_quantity

    self.customer.timed_out = False

# INTERACTIONS ===============================================================================================

def customer_interaction(self, player):
    print("Player is currently holding item: ", self.player.holding.name, ", (", self.player.holding.quantity, " units)")
    success, message, earned = self.customer.fulfill_order(player)
    
    self.dialogue_text = message
    self.dialogue_until = pygame.time.get_ticks() + 2500

    if success:
        self.GUI.MONEY.text = int(self.GUI.MONEY.text) + earned
        if self.player.holding is not None:
            print("Player is currently holding item: ", self.player.holding.name, ", (", self.player.holding.quantity, " units)")
        else:
            print("Player is no longer holding anything.")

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

            elif obj == self.customer:
                customer_interaction(self, self.player)