import pygame
from classes import Character


class Customer(Character):
    """A shop customer. NPCManager controls movement and lifecycle."""

    HITBOX_SIZE = 24

    def __init__(self, sprite, customer_type, start_position,
                 order_name, order_quantity, patience, reward, speed=90):

        start_x, start_y = start_position
        super().__init__("customer", sprite, 0, 0)

        # Keep the visual sprite, but use a smaller foot/occupancy box.
        # The old full-sprite hitbox was wider than a tile and caused
        # customers to collide even when standing on neighbouring tiles.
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
