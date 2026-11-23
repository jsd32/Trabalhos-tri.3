import pygame
import modules

def draw_counter_menu(self):

    # Darken the game screen
    overlay = pygame.Surface(self.game_screen.get_size(), pygame.SRCALPHA)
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