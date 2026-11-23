import pygame
import modules
import database


class Ranking:
    def __init__(self, screen, gameStateManager):
        self.screen = screen
        self.gameStateManager = gameStateManager
        self.title_font = pygame.font.Font(None, 42)
        self.row_font = pygame.font.Font(None, 27)

    def run(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE, pygame.K_RETURN):
                self.gameStateManager.set_state("title")
                return

        self.screen.fill((34, 32, 52))
        title = self.title_font.render("HIGH SCORES", True, (255, 255, 255))
        self.screen.blit(title, title.get_rect(center=(self.screen.get_width() // 2, 65)))

        headers = self.row_font.render("RANK     PLAYER             SCORE       DIFFICULTY", True, (220, 190, 130))
        self.screen.blit(headers, (55, 125))

        scores = database.get_top_scores(10)
        if not scores:
            empty = self.row_font.render("No records yet. Complete a game to appear here!", True, (220, 220, 220))
            self.screen.blit(empty, empty.get_rect(center=(self.screen.get_width() // 2, 220)))
        else:
            for index, (name, score, difficulty, achieved_at) in enumerate(scores):
                y = 165 + index * 29
                short_name = name[:16]
                short_difficulty = difficulty[:12]
                row = self.row_font.render(
                    f"{index + 1:>2}.     {short_name:<16} {score:>7}       {short_difficulty}",
                    True, (255, 255, 255)
                )
                self.screen.blit(row, (55, y))

        footer = modules.small_font.render("PRESS ESC / ENTER TO RETURN", True, (180, 175, 190))
        self.screen.blit(footer, footer.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() - 35)))
