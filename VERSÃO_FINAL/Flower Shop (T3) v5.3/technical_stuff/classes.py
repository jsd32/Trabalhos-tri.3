import pygame
import technical_stuff.modules as modules

# ENTITIES ==========================

class Character:
    def __init__(self, name, sprite, x, y, holding = None):
        self.name = name
        self.sprite = sprite
        self.x = x * 64 - sprite.get_width() / 2
        self.y = y * 64 - sprite.get_height() / 2
        self.holding = holding
        self.hitbox = pygame.Rect(self.x, self.y, self.sprite.get_width(), self.sprite.get_height())
        #self.hitbox_border = pygame.draw.rect(self.sprite, (255, 0, 0), (0, 0, self.sprite.get_width(), self.sprite.get_height()), 1)
        # ↑ un-comment to turn on hitboxes ↑
    
    def set_position(self, x, y):
        self.x = x - self.sprite.get_width() / 2
        self.y = y - self.sprite.get_height() / 2

        self.hitbox.x = self.x
        self.hitbox.y = self.y

    def set_sprite(self, new_sprite):
        self.sprite = new_sprite

        self.x = self.hitbox.centerx - self.sprite.get_width() / 2
        self.y = self.hitbox.bottom - self.sprite.get_height()
    
class MC(Character):
    def __init__(self, name, sprite, x, y, holding=None):
        super().__init__(name, sprite, x, y, holding)
        
    
    def is_beside_of(self, other_character):
        my = self.hitbox
        other = other_character.hitbox

        horizontal_overlap = (
            my.top < other.bottom and
            my.bottom > other.top
        )

        vertical_overlap = (
            my.left < other.right and
            my.right > other.left
        )

        if horizontal_overlap:
            if abs(my.right - other.left) <= 5:
                return True
            if abs(my.left - other.right) <= 5:
                return True

        if vertical_overlap:
            if abs(my.bottom - other.top) <= 5:
                return True
            if abs(my.top - other.bottom) <= 5:
                return True

        return False

    def is_holding(self, thing):
        if self.holding is not None:
            if self.holding.item_type == thing:
                return True

    def pick_up(self, item):
        self.holding = item

    def drop_item(self):
        item = self.holding
        self.holding = None
        return item

class Thing:
    def __init__(self, name, sprite, x, y, interactable):
        self.name = name
        self.sprite = sprite
        self.x = x * 64 - sprite.get_width() / 2
        self.y = y * 64 - sprite.get_height() / 2
        self.inter = interactable
        self.hitbox = pygame.Rect(self.x, self.y, self.sprite.get_width(), self.sprite.get_height())
        #self.hitbox_border = pygame.draw.rect(self.sprite, (255, 0, 0), (0, 0, self.sprite.get_width(), self.sprite.get_height()), 1)
        # ↑ un-comment to turn on hitboxes ↑
    
    def set_position(self, x, y):
        self.x = x - self.sprite.get_width() / 2
        self.y = y - self.sprite.get_height() / 2

        self.hitbox.x = self.x
        self.hitbox.y = self.y


# ITEMS ===============================================

class Item:
    def __init__(self, name, quantity, sprite):
        self.name = name
        self.quantity = quantity
        self.sprite = sprite


class Flower(Item):
    def __init__(self, name, quantity, sprite):
        super().__init__(name, quantity, sprite)
        self.item_type = "flower"

# GUI CLASSES =========================================
class Button:
    def __init__(self, screen, x, y, image, scale):
        self.screen = screen

        width = image.get_width()
        height = image.get_height()

        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False
    
    def draw(self):
        self.screen.blit(self.image, self.rect)

class Info:
    def __init__(self, screen, x, y, sprite = None, text = None):
        self.screen = screen
        self.x = x
        self.y = y
        self.sprite = sprite
        self.text = text

    def draw(self):
        if self.sprite is None and self.text is None:
            return

        elif self.sprite is None:
            modules.renblit(
                self.screen, self.text, True, (0,0,0),
                self.x, self.y, modules.small_font
            )

        elif self.text is None:
            self.screen.blit(self.sprite, (self.x, self.y))

        else:
            self.screen.blit(self.sprite, (self.x, self.y))

            modules.renblit(
                self.screen, self.text, True, (0,0,0),
                self.x + self.sprite.get_width() + 4,
                self.y,
                modules.small_font,
                center_y=self.y + self.sprite.get_height() / 2
            )