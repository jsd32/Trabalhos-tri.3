import pygame
import backend.database as database

class Ranking:
    def __init__(self, screen, manager):
        self.screen, self.manager = screen, manager
        self.title_font = pygame.font.Font(None, 42)
        self.header_font = pygame.font.Font(None, 22)
        self.row_font = pygame.font.Font(None, 21)
        self.columns = [(34, "RANK", 46), (88, "PLAYER", 156), (250, "SCORE", 86), (344, "DIFFICULTY", 112), (466, "DATE", 150)]

    def run(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.manager.set_state(self.manager.ranking_return)
        self.screen.fill((34, 32, 52))
        title = self.title_font.render('HIGH SCORES', True, (255, 255, 255))
        self.screen.blit(title, title.get_rect(center=(320, 54)))
        table = pygame.Rect(24, 94, 592, 360)
        pygame.draw.rect(self.screen, (43, 40, 60), table, border_radius=8)
        pygame.draw.rect(self.screen, (108, 98, 122), table, 1, border_radius=8)
        for x, label, width in self.columns:
            header = self.header_font.render(label, True, (220, 190, 130))
            self.screen.blit(header, (x, 112))
        scores = database.get_top_scores(10)
        if not scores:
            empty = self.row_font.render('No scores recorded yet.', True, (225, 220, 220))
            self.screen.blit(empty, empty.get_rect(center=(320, 210)))
        for index, (name, score, diff, date) in enumerate(scores[:10]):
            y = 145 + index * 29
            if index % 2 == 0:
                pygame.draw.rect(self.screen, (51, 47, 67), (32, y - 3, 576, 26), border_radius=4)
            date = date.replace('T', ' ')[:16]
            values = [str(index + 1), name[:16], str(score), diff[:10], date]
            for value, (x, _header, width) in zip(values, self.columns):
                font = self.row_font
                rendered = font.render(value, True, (240, 235, 230))
                if rendered.get_width() > width:
                    while len(value) > 3 and font.size(value)[0] > width:
                        value = value[:-1]
                    rendered = font.render(value, True, (240, 235, 230))
                self.screen.blit(rendered, (x, y))
        back = pygame.Rect(245, 462, 150, 38)
        pygame.draw.rect(self.screen, (75, 65, 85), back, border_radius=5)
        pygame.draw.rect(self.screen, (190, 170, 145), back, 2, border_radius=5)
        foot = self.row_font.render('BACK', True, (240, 235, 230))
        self.screen.blit(foot, foot.get_rect(center=back.center))
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and back.collidepoint(event.pos):
                self.manager.set_state(self.manager.ranking_return)
