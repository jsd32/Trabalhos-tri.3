import pygame
import technical_stuff.modules as modules
from technical_stuff.classes import Button
import design.sprites as sprites

def draw_counter_menu(self, events):
    overlay = pygame.Surface(self.game_screen.get_size(), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 165))
    self.game_screen.blit(overlay, (0, 0))
    menu_rect = pygame.Rect(75, 55, 330, 270)
    pygame.draw.rect(self.game_screen, (45, 40, 55), menu_rect, border_radius=10)
    pygame.draw.rect(self.game_screen, (190, 170, 145), menu_rect, 2, border_radius=10)
    title = modules.main_font.render("SHOP DETAILS", True, (255, 255, 255))
    self.game_screen.blit(title, title.get_rect(center=(menu_rect.centerx, menu_rect.y + 32)))
    hint = modules.small_font.render("Press ESC to return", True, (180, 170, 188))
    self.game_screen.blit(hint, hint.get_rect(center=(menu_rect.centerx, menu_rect.y + 62)))
    score = self.current_score()
    score_text = modules.main_font.render(f"Current Score: {score}", True, (240, 225, 200))
    self.game_screen.blit(score_text, score_text.get_rect(center=(menu_rect.centerx, menu_rect.y + 105)))
    self.ranking_btn = pygame.Rect(menu_rect.centerx - 85, menu_rect.y + 135, 170, 38)
    pygame.draw.rect(self.game_screen, (82, 75, 102), self.ranking_btn, border_radius=5)
    pygame.draw.rect(self.game_screen, (196, 175, 148), self.ranking_btn, 2, border_radius=5)
    rank_text = modules.main_font.render("RANKING", True, (250, 242, 230))
    self.game_screen.blit(rank_text, rank_text.get_rect(center=self.ranking_btn.center))
    self.quit_btn = Button(
        self.game_screen,
        self.game_screen.get_width()/2 - sprites.quit_btn.get_width()*5/2,
        menu_rect.y + 188,
        sprites.quit_btn,
        5
    )
    self.quit_btn.draw()
