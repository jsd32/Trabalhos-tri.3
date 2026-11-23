
import pygame
import modules
from classes import Character


class Customer(Character):

    def __init__(self, sprite, type, route, order_name, order_quantity, patience, reward, speed=90):

        # Start at the first point of the route.
        start_x, start_y = route[0]

        super().__init__("customer", sprite, 0, 0)
        self.set_position(start_x, start_y)

        # ROUTE
        self.route = route
        self.path = route[1:]
        self.path_index = 0

        # ORDER
        self.order_name = order_name
        self.order_quantity = order_quantity
        self.reward = reward

        # BEHAVIOUR
        self.type = type
        self.patience = patience
        self.speed = speed

        self.state = "ENTERING"
        print("CUSTOMER ENTERING\n")
        self.waiting_since = None
        self.timed_out = False

    def update(self, dt, screen, solid_objects, tile_map, player):

        # WAITING =================================================

        if self.state == "WAITING" or self.state == "THRIFTING":

            elapsed = pygame.time.get_ticks() - self.waiting_since

            if elapsed >= self.patience:
                print("CUSTOMER LEAVING\n")
                self.timed_out = True
                self.start_leaving()

            return

        # MOVEMENT =================================================

        if self.state not in ("ENTERING", "LEAVING"):
            return

        # Have we reached the end of the route?
        if self.path_index >= len(self.path):

            if self.state == "ENTERING":
                self.state = "WAITING"
                self.waiting_since = pygame.time.get_ticks()

            else:
                self.state = "FINISHED"

            return

        # Current destination
        target_x, target_y = self.path[self.path_index]

        dx = target_x - self.hitbox.centerx
        dy = target_y - self.hitbox.centery

        # We move horizontally first, then vertically.
        step = self.speed * dt

        new_x = self.x
        new_y = self.y

        if abs(dx) > 1:

            movement = min(step, abs(dx))

            if dx > 0:
                new_x += movement
            else:
                new_x -= movement

        elif abs(dy) > 1:

            movement = min(step, abs(dy))

            if dy > 0:
                new_y += movement
            else:
                new_y -= movement

        # COLLISION =================================================

        blocked = modules.check_collision(
            new_y,
            new_x,
            self.hitbox.width,
            self.hitbox.height,
            screen,
            [obj for obj in solid_objects if obj is not self],
            tile_map
        )

        # Customers cannot walk through the player either.
        proposed_hitbox = pygame.Rect(
            round(new_x),
            round(new_y),
            self.hitbox.width,
            self.hitbox.height
        )

        if proposed_hitbox.colliderect(player.hitbox):
            blocked = True

        if not blocked:

            self.x = new_x
            self.y = new_y

            self.hitbox.topleft = (
                round(self.x),
                round(self.y)
            )

        # WAYPOINT CHECK ============================================

        if (
            abs(target_x - self.hitbox.centerx) <= 1
            and abs(target_y - self.hitbox.centery) <= 1
        ):

            self.set_position(target_x, target_y)
            self.path_index += 1

            if self.path_index >= len(self.path):
                if self.type == "commissioner":
                    if self.state == "ENTERING":
                        self.state = "WAITING"
                        self.waiting_since = pygame.time.get_ticks()
                        print("CUSTOMER IS WAITING\n")
                        print("CUSTOMER WANTS ", self.order_name)
                    else:
                        self.state = "FINISHED"
                elif self.type == "thrifter":
                    if self.state == "ENTERING":
                        self.state = "THRIFTING"
                        self.waiting_since = pygame.time.get_ticks()
                        print("CUSTOMER IS THRIFTING\n")   

    # LEAVING =======================================================

    def start_leaving(self):

        self.state = "LEAVING"

        # Reverse the original route.
        self.path = list(reversed(self.route[:-1]))

        self.path_index = 0

    # ORDER =========================================================

    def fulfill_order(self, player):

        if self.state != "WAITING" or self.type != "commissioner":
            return False, "They don't want to talk right now.", 0

        item = player.holding

        if item is None:
            return False, "You aren't holding anything.", 0

        if item.name != self.order_name:
            print("Player is currently holding item: ", player.holding, "\n")
            print("Customer wanted: ", self.order_name)
            return False, "That's not what they ordered.", 0
        

        if item.quantity < self.order_quantity:
            return False, "You don't have enough flowers.", 0

        # Remove the purchased flowers.
        print("Player gave Customer ", player.holding.name)
        item.quantity -= self.order_quantity

        if item.quantity <= 0:
            player.drop_item()
        # Customer is satisfied.
        self.start_leaving()

        return True, "The customer is pleased!", self.reward
