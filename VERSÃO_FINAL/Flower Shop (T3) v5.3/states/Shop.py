import pygame
import random
import copy
from design.GUI import GUI
import design.maps as maps
import technical_stuff.modules as modules
import technical_stuff.handle as handle
import design.sprites as sprites
import technical_stuff.entities as entities
import design.shop_decor as shop_decor
from technical_stuff.npc_manager import NPCManager


class Shop:
    VIRTUAL_SIZE = (640, 512)

    def __init__(self, screen, gameStateManager):
        self.screen = screen
        self.game_screen = pygame.Surface((480, 384))
        self.game_screen.fill((255, 255, 255))
        self.dialogue_box = pygame.Surface((480, 128))
        self.dialogue_box.fill((34, 32, 52))
        self.gameStateManager = gameStateManager

        self.paused = False
        self.pause_started = None
        self.was_frozen = False
        self.freeze_started = None
        self.day = 1
        self.day_target = self.target_for_day(1)
        self.supplier_open = False
        self.offer = None
        self.transition = None
        self.finish_after_transition = False
        self.closing_for_day = False
        self.tutorial_open = False
        self.tutorial_page = 0
        self.tutorial_pages = [
            ("WELCOME TO FLOWER SHOP", "Run your shop for five days. Earn the daily goal from customers to close the day. Your money carries over, and the required balance rises each day."),
            ("MOVEMENT & INTERACTION", "Move with WASD or the arrow keys. Press Z beside customers and shop objects. P or ESC opens the pause menu; F11 toggles fullscreen."),
            ("COMMISSIONERS", "Commissioners wait for an order. Hold Flower, stand beside them, and press Z to deliver the requested amount. Successful orders earn coins."),
            ("STOCK & THRIFTERS", "Hold Flower and interact with the OFF box to place one unit for sale. Thrifters browse beside the box and may buy from its stock when they leave."),
            ("SUPPLIER & DAILY GOALS", "Interact with the door/window to see a supplier offer. Buy only if you can afford it. Reach the required balance; then arrivals stop and the shop closes. Press ENTER to begin, or ESC to skip."),
        ]
        self.run_started = pygame.time.get_ticks()
        self.dialogue_text = None
        self.dialogue_until = 0
        self.start_time = pygame.time.get_ticks()
        self.last_update = pygame.time.get_ticks()

        self.entities = entities.create_entity(self.game_screen, maps.shop)
        self.player = self.entities["player"]
        self.door = self.entities["door"]
        self.off_box = self.entities["off_box"]
        self.counter = self.entities["counter"]
        self.solid_objects = self.entities["solid_objects"]
        self.interactables = self.entities["interactables"]
        self.draw_objects = self.entities["draw_objects"]
        # Furniture collision boxes, matching the current decorative sprite
        # positions and scales (the artwork itself remains unchanged).
        class DecorSolid:
            def __init__(self, rect):
                self.hitbox = pygame.Rect(rect)
        self.furniture_solids = [
            DecorSolid((48, 105, 24, 30)),   # chair
            DecorSolid((50, 183, 30, 26)),   # mini table
        ]
        self.solid_objects.extend(self.furniture_solids)
        self.GUI = GUI(self.game_screen)
        self.tile_map = maps.shop
        self.npc_manager = NPCManager(self)

        self.decorations = []
        self.decoration_positions = []
        self.supplier_yes = pygame.Rect(330, 337, 112, 42)
        self.supplier_no = pygame.Rect(458, 337, 112, 42)
        self.pause_resume = pygame.Rect(245, 270, 150, 38)
        self.pause_title = pygame.Rect(245, 368, 150, 38)
        self.pause_ranking = pygame.Rect(245, 320, 150, 38)

    @staticmethod
    def target_for_day(day):
        return 100 + (day - 1) * 50

    def reset_run(self):
        self.day = 1
        self.day_target = self.target_for_day(1)
        self.tutorial_open = True
        self.tutorial_page = 0
        self.supplier_open = False
        self.offer = None
        self.transition = None
        self.finish_after_transition = False
        self.closing_for_day = False
        self.paused = False
        self.pause_started = None
        self.was_frozen = False
        self.freeze_started = None
        self.dialogue_text = None
        self.dialogue_until = 0
        self.player.set_position(73, 82)
        self.player.set_sprite(sprites.p_idle)
        self.run_started = pygame.time.get_ticks()
        self.start_time = self.run_started
        self.last_update = self.run_started
        self.GUI.MONEY.text = 0
        self.GUI.DAYS.text = 1
        self.GUI.OFF_quantity.text = 0
        old_customers = list(self.npc_manager.customers)
        for collection in (self.solid_objects, self.interactables, self.draw_objects):
            collection[:] = [obj for obj in collection if obj not in old_customers]
        self.npc_manager.customers.clear()
        self.npc_manager.active_customer = None
        self.npc_manager.last_spawn = self.run_started
        self.npc_manager.occupied_off_box_spots.clear()
        self.npc_manager.occupied_queue_spots.clear()
        self.npc_manager.failed = 0
        self.npc_manager.served = 0
        self.npc_manager.set_day(1)
        self.npc_manager.reopen()
        self.player.holding = copy.copy(self.entities['flower'])

    def draw_tutorial(self):
        if not self.tutorial_open:
            return
        shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        shade.fill((8, 7, 14, 210))
        self.screen.blit(shade, (0, 0))
        panel = pygame.Rect(92, 74, 456, 364)
        pygame.draw.rect(self.screen, (43, 39, 57), panel, border_radius=10)
        pygame.draw.rect(self.screen, (198, 174, 146), panel, 3, border_radius=10)
        title, body = self.tutorial_pages[self.tutorial_page]
        title_surf = modules.main_font.render(title, True, (248, 224, 190))
        self.screen.blit(title_surf, title_surf.get_rect(center=(panel.centerx, panel.y + 46)))
        body_font = pygame.font.Font("img/other/pixel-font.otf", 18)
        words = body.split()
        lines, line = [], ""
        max_width = panel.w - 54
        for word in words:
            candidate = word if not line else line + " " + word
            if body_font.size(candidate)[0] > max_width and line:
                lines.append(line); line = word
            else:
                line = candidate
        if line:
            lines.append(line)
        for index, line_text in enumerate(lines):
            rendered = body_font.render(line_text, True, (239, 233, 223))
            self.screen.blit(rendered, (panel.x + 27, panel.y + 110 + index * 29))
        progress = modules.small_font.render(f"{self.tutorial_page + 1} / {len(self.tutorial_pages)}", True, (178, 166, 186))
        self.screen.blit(progress, progress.get_rect(center=(panel.centerx, panel.bottom - 54)))
        hint_text = "ENTER / SPACE: next    ESC: skip"
        hint = modules.small_font.render(hint_text, True, (218, 204, 185))
        self.screen.blit(hint, hint.get_rect(center=(panel.centerx, panel.bottom - 24)))

    def generate_offer(self):
        price = random.randint(8, 18)
        quantity = random.randint(2, 5)
        self.offer = {'flower': 'Flower', 'quantity': quantity, 'price': price}

    def accept_offer(self):
        if not self.offer:
            return
        coins = int(self.GUI.MONEY.text)
        if coins < self.offer['price']:
            self.dialogue_text = "I can't afford that offer."
            self.dialogue_until = pygame.time.get_ticks() + 2000
            self.supplier_open = False
            return
        coins -= self.offer['price']
        self.GUI.MONEY.text = coins
        if self.player.holding is None:
            stock = copy.copy(self.entities['flower'])
            stock.quantity = 0
            self.player.pick_up(stock)
        self.player.holding.quantity += self.offer['quantity']
        self.dialogue_text = f"Bought {self.offer['quantity']} Flower."
        self.dialogue_until = pygame.time.get_ticks() + 2200
        self.supplier_open = False
        self.offer = None

    def draw_supplier(self):
        # Calm, centered supplier panel; all artwork is from the existing assets.
        shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        shade.fill((12, 10, 20, 190))
        self.screen.blit(shade, (0, 0))
        panel = pygame.Rect(68, 64, 504, 384)
        pygame.draw.rect(self.screen, (39, 35, 54), panel, border_radius=12)
        pygame.draw.rect(self.screen, (203, 177, 146), panel, 2, border_radius=12)
        header = pygame.Rect(panel.x + 12, panel.y + 12, panel.w - 24, 48)
        pygame.draw.rect(self.screen, (58, 52, 75), header, border_radius=7)
        title_font = pygame.font.Font("img/other/pixel-font.otf", 23)
        body_font = pygame.font.Font("img/other/pixel-font.otf", 18)
        small_font = pygame.font.Font("img/other/pixel-font.otf", 15)
        title = title_font.render("FLOWER SUPPLIER", True, (248, 224, 188))
        self.screen.blit(title, title.get_rect(center=header.center))

        supplier_area = pygame.Rect(panel.x + 24, panel.y + 76, 150, 180)
        pygame.draw.rect(self.screen, (49, 45, 64), supplier_area, border_radius=8)
        cat_sprite = pygame.transform.scale(sprites.cat, (int(sprites.cat.get_width() * 1.25), int(sprites.cat.get_height() * 1.25)))
        self.screen.blit(cat_sprite, cat_sprite.get_rect(center=supplier_area.center))

        offer_area = pygame.Rect(panel.x + 190, panel.y + 76, 286, 180)
        pygame.draw.rect(self.screen, (49, 45, 64), offer_area, border_radius=8)
        pygame.draw.rect(self.screen, (126, 111, 137), offer_area, 1, border_radius=8)
        if not self.offer:
            self.generate_offer()
        offer_lines = ["The supplier is offering...", f"{self.offer['quantity']} x Flower"]
        for i, line in enumerate(offer_lines):
            surf = body_font.render(line, True, (245, 238, 226))
            self.screen.blit(surf, surf.get_rect(center=(offer_area.centerx, offer_area.y + 42 + i * 42)))
        price_y = offer_area.bottom - 42
        coin = pygame.transform.scale(sprites.coin, (22, 22))
        price_text = body_font.render(f"{self.offer['price']} coins", True, (248, 224, 188))
        price_group_w = coin.get_width() + 8 + price_text.get_width()
        price_x = offer_area.centerx - price_group_w // 2
        self.screen.blit(coin, (price_x, price_y - coin.get_height() // 2))
        self.screen.blit(price_text, (price_x + coin.get_width() + 8, price_y - price_text.get_height() // 2))

        question = body_font.render("Take the offer?", True, (244, 224, 194))
        self.screen.blit(question, question.get_rect(center=(panel.centerx, panel.y + 278)))
        self.supplier_yes = pygame.Rect(panel.centerx - 124, panel.y + 306, 108, 42)
        self.supplier_no = pygame.Rect(panel.centerx + 16, panel.y + 306, 108, 42)
        for rect, label in ((self.supplier_yes, "YES"), (self.supplier_no, "NO")):
            pygame.draw.rect(self.screen, (85, 76, 103), rect, border_radius=6)
            pygame.draw.rect(self.screen, (203, 177, 146), rect, 2, border_radius=6)
            text = body_font.render(label, True, (255, 248, 235))
            self.screen.blit(text, text.get_rect(center=rect.center))
        footer = small_font.render("Y / ENTER accept    N / ESC decline", True, (178, 168, 188))
        self.screen.blit(footer, footer.get_rect(center=(panel.centerx, panel.bottom - 12)))

    def current_score(self):
        stats = self.gameStateManager.run_stats
        elapsed = max(0, (pygame.time.get_ticks() - self.run_started) // 1000)
        raw = stats.get('served', 0) * 100 - stats.get('failed', 0) * 35 + max(0, 300 - elapsed)
        multiplier = {'Easy': 1, 'Normal': 2, 'Hard': 3}.get(self.gameStateManager.difficulty, 2)
        return max(0, int(raw * multiplier))

    def begin_day_transition(self):
        if self.transition is not None or int(self.GUI.MONEY.text) < self.day_target:
            return
        # First close the shop: arrivals stop and all present customers leave.
        if not self.closing_for_day:
            self.closing_for_day = True
            self.npc_manager.begin_closing()
            self.dialogue_text = None
            return
        # Keep the existing transition timings/visuals unchanged, but only
        # begin once the customer manager confirms the shop is empty.
        if self.npc_manager.customers:
            return
        self.transition = {'start': pygame.time.get_ticks(), 'phase': 'fade_out', 'next_day': self.day + 1, 'applied': False}
        if self.day >= 5:
            stats = self.gameStateManager.run_stats
            elapsed = max(1, (pygame.time.get_ticks() - self.run_started) // 1000)
            raw = stats.get('served', 0) * 100 - stats.get('failed', 0) * 35 + max(0, 300 - elapsed)
            multiplier = {'Easy': 1, 'Normal': 2, 'Hard': 3}.get(self.gameStateManager.difficulty, 2)
            self.gameStateManager.final_score = max(0, int(raw * multiplier))
            self.finish_after_transition = True

    def update_transition(self, now):
        if self.transition is None:
            return
        elapsed = now - self.transition['start']
        # At full black, apply the next day's state; announce it before fading back.
        if elapsed >= 600 and not self.transition.get('applied') and not self.finish_after_transition:
            self.day = self.transition['next_day']
            self.day_target = self.target_for_day(self.day)
            self.GUI.DAYS.text = self.day
            self.npc_manager.set_day(self.day)
            self.npc_manager.reopen()
            self.closing_for_day = False
            self.transition['applied'] = True
        if elapsed >= 2300:
            self.transition = None
            if self.finish_after_transition:
                self.finish_after_transition = False
                self.gameStateManager.set_state('nameentry')
            return

    def transition_overlay(self, now):
        if self.transition is None:
            return
        elapsed = now - self.transition['start']
        if elapsed < 600:
            alpha = int(255 * max(0, elapsed) / 600)
        elif elapsed < 1700:
            alpha = 255
        else:
            alpha = int(255 * max(0, (2300 - elapsed) / 600))
        shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        shade.fill((0, 0, 0, alpha))
        self.screen.blit(shade, (0, 0))
        if 600 <= elapsed < 1700:
            label = modules.main_font.render("Game Finished" if self.finish_after_transition else f"Day {self.day}", True, (250, 245, 235))
            self.screen.blit(label, label.get_rect(center=self.screen.get_rect().center))

    def draw_pause(self):
        shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        shade.fill((8, 8, 16, 190))
        self.screen.blit(shade, (0, 0))
        panel = pygame.Rect(190, 165, 260, 245)
        pygame.draw.rect(self.screen, (42, 39, 56), panel, border_radius=10)
        pygame.draw.rect(self.screen, (190, 170, 145), panel, 3, border_radius=10)
        title = modules.main_font.render("PAUSED", True, (248, 228, 198))
        self.screen.blit(title, title.get_rect(center=(panel.centerx, panel.y + 34)))
        score_label = modules.small_font.render(f"Current score: {self.current_score()}", True, (240, 225, 200))
        self.screen.blit(score_label, score_label.get_rect(center=(panel.centerx, panel.y + 78)))
        for rect, label in ((self.pause_resume, "RESUME"), (self.pause_ranking, "RANKING"), (self.pause_title, "TITLE")):
            pygame.draw.rect(self.screen, (82, 75, 102), rect, border_radius=5)
            pygame.draw.rect(self.screen, (196, 175, 148), rect, 2, border_radius=5)
            text = modules.small_font.render(label, True, (250, 242, 230))
            self.screen.blit(text, text.get_rect(center=rect.center))

    def _sync_freeze(self, frozen, now):
        if frozen and not self.was_frozen:
            self.freeze_started = now
            self.was_frozen = True
        elif not frozen and self.was_frozen:
            duration = max(0, now - self.freeze_started)
            self.start_time += duration
            self.run_started += duration
            self.npc_manager.last_spawn += duration
            for customer in self.npc_manager.customers:
                if customer.waiting_since is not None:
                    customer.waiting_since += duration
            if self.dialogue_text is not None:
                self.dialogue_until += duration
            self.last_update = now
            self.was_frozen = False
            self.freeze_started = None

    def run(self, events):
        now = pygame.time.get_ticks()
        frozen = self.tutorial_open or self.paused or self.supplier_open or self.transition is not None
        self._sync_freeze(frozen, now)

        # Update world only when gameplay is active.
        if not frozen:
            modules.update_map(self.game_screen, maps.shop)
            handle.movement(self.game_screen, self.player, self.solid_objects)
            dt = min((now - self.last_update) / 1000, 0.05)
            self.last_update = now
            self.npc_manager.update(dt, now)
        else:
            modules.update_map(self.game_screen, maps.shop)

        for event in events:
            if self.tutorial_open:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.tutorial_open = False
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_z):
                        self.tutorial_page += 1
                        if self.tutorial_page >= len(self.tutorial_pages):
                            self.tutorial_open = False
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.tutorial_page += 1
                    if self.tutorial_page >= len(self.tutorial_pages):
                        self.tutorial_open = False
                continue
            if self.supplier_open:
                if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_n):
                    self.supplier_open = False
                    self.offer = None
                elif event.type == pygame.KEYDOWN and event.key in (pygame.K_y, pygame.K_RETURN):
                    self.accept_offer()
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.supplier_yes.collidepoint(event.pos):
                        self.accept_offer()
                    elif self.supplier_no.collidepoint(event.pos):
                        self.supplier_open = False
                        self.offer = None
                continue

            if self.paused:
                if event.type == pygame.KEYDOWN and event.key in (pygame.K_p, pygame.K_ESCAPE, pygame.K_RETURN):
                    self.paused = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                    self.paused = False
                    self.gameStateManager.set_state('title')
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.pause_resume.collidepoint(event.pos):
                        self.paused = False
                    elif self.pause_ranking.collidepoint(event.pos):
                        self.gameStateManager.ranking_return = 'shop'
                        self.gameStateManager.set_state('ranking')
                    elif self.pause_title.collidepoint(event.pos):
                        self.paused = False
                        self.gameStateManager.set_state('title')
                continue

            if self.transition is not None:
                continue

            if event.type == pygame.KEYDOWN and event.key in (pygame.K_p, pygame.K_ESCAPE):
                self.paused = True
                continue
            if self.closing_for_day:
                # Customers are being escorted out; avoid reopening menus or
                # initiating interactions that would delay the closing sequence.
                continue
            if handle.event(event, self.player) == "interacted":
                handle.interactions(self)

        now = pygame.time.get_ticks()
        if self.transition is not None:
            self.update_transition(now)
        elif not self.paused and not self.supplier_open:
            self.begin_day_transition()

        # Freeze bookkeeping handles tutorial, pause, supplier and day transitions.
        frozen = self.tutorial_open or self.paused or self.supplier_open or self.transition is not None
        self._sync_freeze(frozen, now)

        if self.dialogue_text is not None and not frozen and now >= self.dialogue_until:
            self.dialogue_text = None
            self.player.set_sprite(sprites.p_idle)

        # Draw scene layers.
        shop_decor.draw_floor(self.game_screen)
        self.game_screen.blit(self.player.sprite, (self.player.x, self.player.y))
        for obj in self.draw_objects:
            self.game_screen.blit(obj.sprite, (obj.x, obj.y))
        shop_decor.draw_flower_props(self.game_screen)
        if self.player.holding is not None:
            modules.float_item(self.game_screen, self.player)
        timer_now = self.freeze_started if frozen and self.freeze_started is not None else now
        self.GUI.run(events, self.start_time, offset=(80, 0), now_override=timer_now)

        self.screen.fill((34, 32, 52))
        self.screen.blit(self.game_screen, (80, 0))
        target_text = modules.small_font.render(f"Balance goal: {self.day_target}", True, (210, 198, 180))
        target_rect = target_text.get_rect(center=(320, 50))
        goal_panel = target_rect.inflate(12, 6)
        pygame.draw.rect(self.screen, (38, 34, 50), goal_panel, border_radius=4)
        pygame.draw.rect(self.screen, (160, 143, 126), goal_panel, 1, border_radius=4)
        self.screen.blit(target_text, target_rect)
        pygame.draw.rect(self.screen, (168, 152, 147), (80, 0, 480, 384), 3)
        if self.supplier_open:
            self.draw_supplier()
        if self.transition is not None:
            self.transition_overlay(pygame.time.get_ticks())
        if self.paused:
            self.draw_pause()
        if self.tutorial_open:
            self.draw_tutorial()

        self.dialogue_box.fill((34, 32, 52))
        if self.dialogue_text is not None:
            modules.c_print(self, self.dialogue_text)
        else:
            modules.c_print(self, "--• Press Z to interact •--------------------------------- (AWSD or arrow keys to move)", (70, 66, 102))
        if not self.supplier_open and self.transition is None and not self.tutorial_open and not self.paused:
            self.screen.blit(self.dialogue_box, (80, 384))
