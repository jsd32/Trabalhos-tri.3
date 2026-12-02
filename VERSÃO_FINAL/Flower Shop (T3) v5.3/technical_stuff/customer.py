import pygame
from technical_stuff.classes import Character
import design.sprites as sprites
import random


class Customer(Character):

    HITBOX_SIZE = 24

    def __init__(self, sprite, customer_type, start_position,
                 order_name, order_quantity, patience, reward, speed=90):

        start_x, start_y = start_position
        super().__init__("customer", sprite, 0, 0)

        self.hitbox = pygame.Rect(0, 0, self.HITBOX_SIZE, self.HITBOX_SIZE)
        self.hitbox.center = (round(start_x), round(start_y))
        self._sync_sprite_position()

        self.type = customer_type
        self.order_name = order_name
        self.order_quantity = order_quantity
        self.patience = patience
        self.reward = reward
        self.speed = speed

        self.state = "ENTERING"
        self.waiting_since = None
        self.timed_out = False

        self.destination = None
        self.target_spot = None
        self.path = []
        self.path_index = 0

        palette=random.choice([(80,145,220),(95,180,115),(175,115,210),(225,155,85),(210,105,125)])
        def tint(frame):
            tinted=frame.copy()
            overlay=pygame.Surface(frame.get_size(),pygame.SRCALPHA)
            overlay.fill((*palette,255))
            tinted.blit(overlay,(0,0),special_flags=pygame.BLEND_RGBA_MULT)
            return tinted
        if self.type == "commissioner":
            idle_frames = [tint(f) for f in sprites.c_idle_frames]
            walk_frames = [tint(f) for f in sprites.c_walk_frames]
        else:
            idle_frames = [tint(f) for f in sprites.t_idle_frames]
            walk_frames = [tint(f) for f in sprites.t_walk_frames]

        self.animations = {
            "idle": sprites.Animation(idle_frames),
            "walk": sprites.Animation(walk_frames)
        }

        self.current_animation = self.animations["idle"]
        self.sprite = self.current_animation.get_image()
        self._sync_sprite_position()

        self.current_animation = self.animations["idle"]
        self.sprite = self.current_animation.get_image()

    def set_animation(self, animation_name):
        if self.current_animation != self.animations[animation_name]:
            self.current_animation = self.animations[animation_name]
            self.current_animation.reset()

    def update_animation(self, dt):
        self.current_animation.update(dt * 1000)
        self.sprite = self.current_animation.get_image()
        self._sync_sprite_position()

    def _sync_sprite_position(self):
        """Keep the drawn sprite centred on its smaller collision box."""
        self.x = self.hitbox.centerx - self.sprite.get_width() / 2
        self.y = self.hitbox.centery - self.sprite.get_height() / 2

    def set_path(self, path):
        self.path = list(path)
        self.path_index = 0

    def arrive(self):
        """Called by NPCManager after reaching the assigned destination."""
        if self.state == "ENTERING":
            if self.type == "commissioner":
                self.state = "WAITING"
                print("CUSTOMER IS WAITING:", self.order_name)
            else:
                self.state = "THRIFTING"
                print("CUSTOMER IS THRIFTING")

            self.waiting_since = pygame.time.get_ticks()

        elif self.state == "LEAVING":
            self.state = "FINISHED"

    def start_leaving(self):
        """Request an exit; NPCManager will give the customer the travel turn."""
        if self.state not in ("LEAVING", "FINISHED", "EXIT_QUEUE"):
            self.state = "EXIT_QUEUE"
            self.path = []
            self.path_index = 0

    def update_patience(self):
        if self.state not in ("WAITING", "THRIFTING"):
            return

        if pygame.time.get_ticks() - self.waiting_since >= self.patience:
            self.timed_out = True
            self.start_leaving()

    def fulfill_order(self, player):
        if self.state != "WAITING" or self.type != "commissioner":
            return False, "They don't want to talk right now.", 0

        item = player.holding

        if item is None:
            return False, "You aren't holding anything.", 0

        if item.name != self.order_name:
            return False, "That's not what they ordered.", 0

        if item.quantity < self.order_quantity:
            return False, "You don't have enough flowers.", 0

        item.quantity -= self.order_quantity

        if item.quantity <= 0:
            player.drop_item()

        self.start_leaving()
        return True, "The customer is pleased!", self.reward
