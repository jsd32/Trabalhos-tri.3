import pygame
import modules
from classes import Button
import sprites

def draw_counter_menu(self, events):

    # Darken the game screen
    overlay = pygame.Surface(self.game_screen.get_size(), pygame.SRCALPHA)

    self.quit_btn = Button(
    self.game_screen,
    self.game_screen.get_width()/2 - sprites.quit_btn.get_width()*5/2,
    overlay.get_height()/3*2 - sprites.quit_btn.get_height()*5/2,
    sprites.quit_btn,
    5
    )
    overlay.fill((0, 0, 0, 150))

    self.game_screen.blit(overlay, (0, 0))

    # Menu background
    menu_rect = pygame.Rect(100, 80, 280, 220)

    pygame.draw.rect(
        self.game_screen,
        (45, 40, 55),
        menu_rect,
        border_radius=10
    )

    # Menu title
    title = modules.main_font.render(
        "• SHOP DETAILS •",
        True,
        (255, 255, 255)
    )

    title_x = menu_rect.centerx - title.get_width() / 2
    title_y = menu_rect.y + 20

    self.game_screen.blit(title, (title_x, title_y))
    modules.renblit(self.game_screen, "--- Press Esc to exit ---", True, (65, 60, 75), self.game_screen.get_width()/2-93, title_y + 25, modules.small_font)
    self.quit_btn.draw()