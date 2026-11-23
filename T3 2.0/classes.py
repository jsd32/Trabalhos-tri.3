import pygame

#CHARACTER CLASSES ==========================

class Character:
    def __init__(self, name, sprite, x, y):
        self.name = name
        self.sprite = sprite
        self.x = x * 64 - sprite.get_width() / 2
        self.y = y * 64 - sprite.get_height() / 2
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
    def __init__(self, name, sprite, x, y):
        super().__init__(name, sprite, x, y)
        self.hitbox.x = self.x
        self.hitbox.y = self.y
        self.holding = "flower"
        
    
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
        if self.holding == thing:
            return True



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