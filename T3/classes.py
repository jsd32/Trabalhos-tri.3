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
    
class MC(Character):
    def __init__(self, name, sprite, x, y):
        super().__init__(name, sprite, x, y)
        self.hitbox.x = self.x
        self.hitbox.y = self.y
        
    def is_beside_of(self, other_character):
        my = self.hitbox
        other = other_character.hitbox

        if abs(my.left - other.right) <= 5:
            return True

        if abs(my.right - other.left) <= 5:
            return True

        if abs(my.top - other.bottom) <= 5:
            return True

        if abs(my.bottom - other.top) <= 5:
            return True

        return False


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
        #checking mouse position
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                return True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        #acc drawing it :>
        self.screen.blit(self.image, (self.rect.x, self.rect.y))
