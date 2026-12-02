from technical_stuff.classes import Button, Info
import design.sounds as sounds
import design.sprites as sprites
import technical_stuff.handle as handle
import technical_stuff.modules as modules
import pygame

class GUI:
    def __init__(self, game_screen):
        self.game_screen = game_screen

        self.music_sli = Button(
            self.game_screen,
            self.game_screen.get_width() - 10 - sprites.music_slider.get_width(),
            self.game_screen.get_height() - 10 - sprites.music_slider.get_height(),
            sprites.music_slider,
            1
        )

        self.MONEY = Info(game_screen, 10, 10, sprites.coin, 0)
        self.DAYS = Info(game_screen, 10, 32, modules.small_font.render("Day ", True, (0,0,0)), 1)
        self.OFF_quantity = Info(game_screen, game_screen.get_width() - 95, 40, modules.small_font.render("OFF box: ", True, (0,0,0)), 0)
        self.TIME = Info(game_screen,
                        game_screen.get_width() - 78,
                        10, sprites.clock, "00:00")

    # to update the timer, obv
    def update_timer(self, start_time, now_override=None):

        now = pygame.time.get_ticks() if now_override is None else now_override
        elapsed = (now - start_time) // 1000

        minutes, seconds = divmod(elapsed, 60)

        self.TIME.text = f"{minutes:02}:{seconds:02}"
        

    def run(self, events, start_time, offset=(0, 0), now_override=None):

        for event in events:
            if handle.button_click(event, self.music_sli, offset): # MUTE BUTTON

                sounds.toggle_music()
                if sounds.music_muted:
                    self.music_sli.image = sprites.off_slider
                else:
                    self.music_sli.image = sprites.on_slider

        self.music_sli.draw()

        self.MONEY.draw()
        self.DAYS.draw()
        self.OFF_quantity.draw()

        self.update_timer(start_time, now_override)
        self.TIME.draw()