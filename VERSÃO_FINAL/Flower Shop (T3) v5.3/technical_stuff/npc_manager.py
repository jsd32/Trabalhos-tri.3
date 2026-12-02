from collections import deque
import random

import pygame
import technical_stuff.modules as modules
import design.sprites as sprites
from technical_stuff.customer import Customer


def tile_center(row, col, tile_w, tile_h):
    return (col * tile_w + tile_w / 2, row * tile_h + tile_h / 2)


class NPCManager:

    def __init__(self, shop):
        self.shop = shop
        self.customers = []

        self.tile_map = shop.tile_map
        self.tile_h, self.tile_w = modules.set_tile_size(
            shop.game_screen, self.tile_map
        )

        # CUSTOMER STOPPING POSITIONS — easy to adjust manually.
        # Coordinates are (row, column) tile indices in design/maps.py.
        # Current placement is on the OPPOSITE side from the previous layout:
        # thrifters stand ABOVE/front of the OFF box (marker row 6 -> row 5).
        # Keep them adjacent to the OFF box and on walkable tiles.
        THRIFTER_BROWSE_TILES = [(5, 3), (5, 4), (5, 5)]
        # Commissioners stand ABOVE/front of the counter (marker row 3 -> row 2).
        # To adjust: increase row to move down, decrease to move up;
        # increase column to move right, decrease to move left.
        COMMISSIONER_QUEUE_TILES = [(2, 8), (2, 9), (2, 10)]

        self.off_box_spots = [
            tile_center(row, col, self.tile_w, self.tile_h)
            for row, col in THRIFTER_BROWSE_TILES
        ]
        self.queue_spots = [
            tile_center(row, col, self.tile_w, self.tile_h)
            for row, col in COMMISSIONER_QUEUE_TILES
        ]

        self.occupied_off_box_spots = {}
        self.occupied_queue_spots = {}

        self.entrance = tile_center(8, 11, self.tile_w, self.tile_h)
        self.spawn_interval = 6500
        self.max_customers = 4
        self.last_spawn = pygame.time.get_ticks()

        # A single travelling customer prevents head-on traffic jams.
        self.active_customer = None
        self.day=1
        self.difficulty=self.shop.gameStateManager.difficulty
        self.failed=0
        self.served=0
        self.closing = False

    def set_day(self, day):
        self.day=day
        self.closing = False
        # Each day accelerates arrivals and raises the simultaneous customer cap.
        base={'Easy':9000,'Normal':7000,'Hard':5500}.get(self.shop.gameStateManager.difficulty,7000)
        self.spawn_interval=max(2600,base-(day-1)*850)
        self.max_customers=min(6, {'Easy':2,'Normal':3,'Hard':4}.get(self.shop.gameStateManager.difficulty,3)+(day-1))

    def begin_closing(self):
        """Stop arrivals and send every present customer out before day change."""
        if self.closing:
            return
        self.closing = True
        self.active_customer = None
        for customer in self.customers:
            customer.state = "EXIT_QUEUE"
            customer.path = []
            customer.path_index = 0

    def reopen(self):
        self.closing = False

    def update(self, dt, now):
        for customer in self.customers:
            customer.update_animation(dt)

        # During closing, patience is suspended: everyone is simply escorted out.
        if not self.closing:
            for customer in self.customers[:]:
                customer.update_patience()
                if customer.timed_out:
                    self._handle_timeout(customer)
                    customer.timed_out = False

        if self.active_customer is not None:
            self._move_active_customer(dt)
            return

        # Departures take priority over new arrivals. This prevents a new
        # customer from appearing at the entrance while someone is leaving.
        departing = next(
            (c for c in self.customers if c.state == "EXIT_QUEUE"),
            None
        )

        if departing is not None:
            path = self._find_path(departing, self.entrance)
            if path is not None:
                departing.state = "LEAVING"
                departing.set_path(path)
                self.active_customer = departing
                self._move_active_customer(dt)
            return

        if (
            not self.closing
            and now - self.last_spawn >= self.spawn_interval
            and len(self.customers) < self.max_customers
        ):
            self._spawn_customer(now, dt)

    def _spawn_customer(self, now, dt):
        customer_type = random.choice(("commissioner", "thrifter"))
        destination, spot = self._claim_spot(customer_type)

        if spot is None:
            return

        # Do not spawn on top of the player or another obstacle.
        if not self._position_is_clear(self.entrance, None):
            self._release_spot(destination, spot)
            return

        if customer_type == "commissioner":
            order_name = random.choice(("Flower",))
            order_quantity = 1
            patience = int({'Easy':34000,'Normal':26000,'Hard':20000}.get(self.shop.gameStateManager.difficulty,26000) * max(0.68,1-(self.day-1)*0.07))
            if self.day >= 2 and self.shop.gameStateManager.difficulty != 'Easy':
                order_quantity = random.choice([1,2]) if self.day < 4 else random.choice([1,2,2])
            elif self.day >= 3 and self.shop.gameStateManager.difficulty == 'Easy':
                order_quantity = random.choice([1,1,2])
            else:
                order_quantity = 1
            reward = 10 * order_quantity
            sprite = sprites.p_idle
        else:
            order_name = None
            order_quantity = 1
            patience = int({'Easy':36000,'Normal':28000,'Hard':22000}.get(self.shop.gameStateManager.difficulty,28000) * max(0.72,1-(self.day-1)*0.06))
            reward = 5
            sprite = sprites.p_inter

        customer = Customer(
            sprite, customer_type, self.entrance,
            order_name, order_quantity, patience, reward, speed=90
        )
        customer.destination = destination
        customer.target_spot = spot

        path = self._find_path(customer, spot)
        if path is None:
            self._release_spot(destination, spot)
            return

        self.customers.append(customer)
        self.shop.solid_objects.append(customer)
        self.shop.interactables.append(customer)
        self.shop.draw_objects.append(customer)

        customer.set_path(path)
        self.active_customer = customer
        self.last_spawn = now
        print("SPAWNING:", customer_type)

        # Move immediately, rather than waiting an extra frame.
        self._move_active_customer(dt)

    def _claim_spot(self, customer_type):
        if customer_type == "thrifter":
            for spot in self.off_box_spots:
                if spot not in self.occupied_off_box_spots:
                    self.occupied_off_box_spots[spot] = True
                    return "off_box", spot
            # Do not send a thrifter to commissioner queue positions; those
            # destinations are not adjacent to the OFF box and cannot shop.
            return None, None

        for spot in self.queue_spots:
            if spot not in self.occupied_queue_spots:
                self.occupied_queue_spots[spot] = True
                return "queue", spot

        return None, None

    def _release_spot(self, destination, spot):
        if destination == "off_box":
            self.occupied_off_box_spots.pop(spot, None)
        elif destination == "queue":
            self.occupied_queue_spots.pop(spot, None)

    def _position_is_clear(self, center, moving_customer):
        size = Customer.HITBOX_SIZE
        rect = pygame.Rect(0, 0, size, size)
        rect.center = (round(center[0]), round(center[1]))

        if modules.check_collision(
            rect.y, rect.x, rect.width, rect.height,
            self.shop.game_screen, self._static_solids(), self.tile_map
        ):
            return False

        if not self.closing and rect.colliderect(self.shop.player.hitbox):
            return False

        for other in self.customers:
            if other is not moving_customer and rect.colliderect(other.hitbox):
                return False

        return True

    def _static_solids(self):
        return [
            obj for obj in self.shop.solid_objects
            if not isinstance(obj, Customer)
        ]

    def _tile_for_position(self, position):
        col = int(position[0] // self.tile_w)
        row = int(position[1] // self.tile_h)
        return row, col

    def _find_path(self, customer, destination):
        """BFS over walkable tile centres; returns [] if already there,
        a list of pixel-centre waypoints if reachable, or None if blocked.
        """
        start = self._tile_for_position(customer.hitbox.center)
        goal = self._tile_for_position(destination)

        if start == goal:
            current_x, current_y = customer.hitbox.center
            if (
                abs(current_x - destination[0]) <= 1
                and abs(current_y - destination[1]) <= 1
            ):
                return []
            return [destination]

        rows = len(self.tile_map)
        cols = len(self.tile_map[0])
        frontier = deque([start])
        came_from = {start: None}

        neighbours = ((-1, 0), (1, 0), (0, -1), (0, 1))

        while frontier:
            current = frontier.popleft()

            if current == goal:
                break

            for dr, dc in neighbours:
                nxt = (current[0] + dr, current[1] + dc)

                if nxt in came_from:
                    continue
                if not (0 <= nxt[0] < rows and 0 <= nxt[1] < cols):
                    continue

                center = tile_center(nxt[0], nxt[1], self.tile_w, self.tile_h)
                if not self._position_is_clear(center, customer):
                    continue

                came_from[nxt] = current
                frontier.append(nxt)

        if goal not in came_from:
            return None

        tiles = []
        current = goal
        while current != start:
            tiles.append(current)
            current = came_from[current]
        tiles.reverse()

        return [
            tile_center(row, col, self.tile_w, self.tile_h)
            for row, col in tiles
        ]

    def _move_active_customer(self, dt):
        customer = self.active_customer

        if customer is None:
            return

        customer.set_animation("walk")

        if customer.path_index >= len(customer.path):
            self._customer_arrived(customer)
            return

        target_x, target_y = customer.path[customer.path_index]
        current_x, current_y = customer.hitbox.center
        dx = target_x - current_x
        dy = target_y - current_y
        step = customer.speed * dt

        # BFS paths are cardinal, so only one axis changes per waypoint.
        if abs(dx) > 1:
            movement = min(step, abs(dx))
            new_center = (
                current_x + (movement if dx > 0 else -movement),
                current_y
            )
        else:
            movement = min(step, abs(dy))
            new_center = (
                current_x,
                current_y + (movement if dy > 0 else -movement)
            )

        if not self._position_is_clear(new_center, customer):
            # The player may have stepped into the route. Recalculate around
            # the new obstacle; if no route exists, wait and try next frame.
            destination = (
                customer.target_spot
                if customer.state == "ENTERING"
                else self.entrance
            )
            new_path = self._find_path(customer, destination)
            if new_path is not None:
                customer.set_path(new_path)
                customer.set_animation("idle")
            return

        customer.hitbox.center = (round(new_center[0]), round(new_center[1]))
        customer._sync_sprite_position()

        if (
            abs(target_x - customer.hitbox.centerx) <= 1
            and abs(target_y - customer.hitbox.centery) <= 1
        ):
            customer.hitbox.center = (round(target_x), round(target_y))
            customer._sync_sprite_position()
            customer.path_index += 1

        if customer.path_index >= len(customer.path):
            self._customer_arrived(customer)

    def _customer_arrived(self, customer):
        customer.set_animation("idle")

        if customer.state == "ENTERING":
            customer.arrive()
            self.active_customer = None

        elif customer.state == "LEAVING":
            customer.arrive()
            self._delete_customer(customer)
            self.active_customer = None

    def _delete_customer(self, customer):
        if customer in self.customers:
            self.customers.remove(customer)

        for collection in (
            self.shop.solid_objects,
            self.shop.interactables,
            self.shop.draw_objects
        ):
            if customer in collection:
                collection.remove(customer)

        self._release_spot(customer.destination, customer.target_spot)

    def interact(self, customer):
        """Handle the player's interaction with a customer."""
        player = self.shop.player
        success, message, earned = customer.fulfill_order(player)

        self.shop.dialogue_text = message
        self.shop.dialogue_until = pygame.time.get_ticks() + 2500

        if success:
            self.shop.GUI.MONEY.text = (int(self.shop.GUI.MONEY.text) + earned)
            stats=self.shop.gameStateManager.run_stats
            stats['served']=stats.get('served',0)+1
            stats['coins_earned']=stats.get('coins_earned',0)+earned

    def _customer_adjacent_to_off_box(self, customer):
        # Convert the customer's tile to row/column and require Manhattan
        # adjacency to one of the off-box's occupied tiles.
        row, col = self._tile_for_position(customer.hitbox.center)
        box_tiles = {(6, 3), (6, 4), (6, 5)}
        return any(abs(row - br) + abs(col - bc) == 1 for br, bc in box_tiles)

    def _handle_timeout(self, customer):
        if customer.type == 'commissioner':
            self.failed += 1
            stats=self.shop.gameStateManager.run_stats
            stats['failed']=stats.get('failed',0)+1
        if customer.type == "commissioner":
            self.shop.dialogue_text = "Hmph! Bitch >:("
            self.shop.dialogue_until = pygame.time.get_ticks() + 2500
            return

        available = int(self.shop.GUI.OFF_quantity.text)
        if available >= customer.order_quantity and self._customer_adjacent_to_off_box(customer):
            self.shop.dialogue_text = "Hope they like the flowers I bought ^^"
            self.shop.GUI.MONEY.text = int(self.shop.GUI.MONEY.text) + customer.reward
            stats=self.shop.gameStateManager.run_stats
            stats['served']=stats.get('served',0)+1
            stats['coins_earned']=stats.get('coins_earned',0)+customer.reward
            self.shop.GUI.OFF_quantity.text = (
                available - customer.order_quantity
            )
        else:
            self.failed += 1
            stats=self.shop.gameStateManager.run_stats
            stats['failed']=stats.get('failed',0)+1
            self.shop.dialogue_text = "Aww :("

        self.shop.dialogue_until = pygame.time.get_ticks() + 2500
