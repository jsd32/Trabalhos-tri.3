
import pygame
from classes import Button
import sounds
import sprites
import handle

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

    def run(self, events, offset=(0, 0)):

        for event in events:
            if handle.handle_button_click(event, self.music_sli, offset): # MUTE BUTTON

                sounds.toggle_music()
                if sounds.music_muted:
                    self.music_sli.image = sprites.off_slider
                else:
                    self.music_sli.image = sprites.on_slider

        self.music_sli.draw()
