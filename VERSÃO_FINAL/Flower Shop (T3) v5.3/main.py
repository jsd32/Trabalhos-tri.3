# IMPORTS AND STUFF =====================================
import pygame
import sys
from backend.logging_config import logger # Configure logging before importing game modules/assets.
import design.sounds as sounds
from states import Title
from states import Shop
from states import Ranking
from states import Difficulty, NameEntry, Results
import technical_stuff.modules as modules
import backend.database as database


# INITIALIZING =========================================
pygame.init()
pygame.font.init()
pygame.mixer.init()
 
FPS = 60
tile_size = 48
main_font = pygame.font.Font(None, 30)

# MAIN GAME CLASS ==============================
class Game:
    def __init__(self):
        # --- • INITIAL SETUP • ---
        self.virtual_size = (640, 512)
        self.screen = pygame.Surface(self.virtual_size)
        self.display = pygame.display.set_mode(self.virtual_size, pygame.RESIZABLE)
        self.fullscreen = False
        self.viewport = pygame.Rect(0, 0, *self.virtual_size)
        pygame.display.set_caption("Flower Shop Game")
        pygame.display.set_icon(pygame.image.load("img/player/idle.png"))
        self.clock = pygame.time.Clock()

        database.initialise_database()

        # --- • SPRITE LOADING • ---
        modules.load_cursor()


        # --- • MANAGING STATES • ---
        self.GameStateManager = GameStateManager('title')

        self.title = Title.Title(self.screen, self.GameStateManager)
        self.shop = Shop.Shop(self.screen, self.GameStateManager)
        self.GameStateManager.shop = self.shop
        self.ranking = Ranking.Ranking(self.screen, self.GameStateManager)
        self.difficulty_screen = Difficulty.Difficulty(self.screen, self.GameStateManager)
        self.name_entry = NameEntry.NameEntry(self.screen, self.GameStateManager)
        self.results = Results.Results(self.screen, self.GameStateManager)

        self.states = {'title': self.title, 'shop': self.shop, 'ranking': self.ranking, 'difficulty': self.difficulty_screen, 'nameentry': self.name_entry, 'results': self.results}
        sounds.play_bg_music()

# RUNNING ==========================================
    def _map_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.MOUSEBUTTONUP or event.type == pygame.MOUSEMOTION:
            x, y = event.pos
            vx = (x - self.viewport.x) * self.virtual_size[0] / max(1, self.viewport.width)
            vy = (y - self.viewport.y) * self.virtual_size[1] / max(1, self.viewport.height)
            # pygame.event.Event objects do not implement copy(); recreate the event
            # with its original attributes and the position mapped to virtual space.
            mapped_attrs = dict(event.dict)
            mapped_attrs["pos"] = (int(vx), int(vy))
            return pygame.event.Event(event.type, mapped_attrs)
        return event

    def _present(self):
        display_size = self.display.get_size()
        scale = min(display_size[0] / self.virtual_size[0], display_size[1] / self.virtual_size[1])
        size = (max(1, int(self.virtual_size[0] * scale)), max(1, int(self.virtual_size[1] * scale)))
        self.viewport = pygame.Rect(0, 0, *size)
        self.viewport.center = (display_size[0] // 2, display_size[1] // 2)
        self.display.fill((12, 10, 18))
        scaled = pygame.transform.scale(self.screen, size)
        self.display.blit(scaled, self.viewport)
        pygame.display.flip()

    def run(self):
        while True:
            raw_events = pygame.event.get()
            events = []
            for event in raw_events:
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                    self.fullscreen = not self.fullscreen
                    if self.fullscreen:
                        self.display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                    else:
                        self.display = pygame.display.set_mode(self.virtual_size, pygame.RESIZABLE)
                    continue
                if event.type == pygame.VIDEORESIZE and not self.fullscreen:
                    self.display = pygame.display.set_mode(event.size, pygame.RESIZABLE)
                events.append(self._map_event(event))

            state = self.GameStateManager.get_state()
            if state == 'ranking' and any(e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE for e in events):
                self.GameStateManager.set_state(self.GameStateManager.ranking_return)
            else:
                self.states[state].run(events)
            self._present()
            self.clock.tick(FPS)


# GAME STATE MANAGER =============================================
class GameStateManager:
    def __init__(self, cur):
        self.cur = cur
        self.difficulty = 'Normal'
        self.final_score = 0
        self.ranking_return = 'title'
        self.run_started = 0
        self.run_stats = {}
    def start_new_run(self):
        self.run_started = pygame.time.get_ticks()
        self.run_stats = {'served':0, 'failed':0, 'coins_earned':0}
        self.final_score = 0
        if hasattr(self, 'shop'):
            self.shop.reset_run()
    def submit_name(self, name):
        database.save_score(name, self.final_score, self.difficulty)
    def get_state(self):
        return self.cur
    def set_state(self, state):
        self.cur = state

if __name__ == '__main__':
    try:
        game = Game()
        game.run()
    except Exception:
        logger.exception("Unhandled exception caused the game to stop.")
        raise
    finally:
        pygame.quit()
