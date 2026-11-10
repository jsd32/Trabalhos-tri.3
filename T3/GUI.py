import pygame
from classes import Button
import sounds
import sprites

class GUI:
    def __init__(self, game_screen):
        self.game_screen = game_screen
        self.music_sli = Button(self.game_screen, self.game_screen.get_width() - 10 - sprites.music_slider.get_width(), self.game_screen.get_height() - 10 - sprites.music_slider.get_height(), sprites.music_slider, 1)

    def run(self):
        self.music_sli.draw()
        if self.music_sli.clicked and not sounds.music_muted:
            sounds.toggle_music()
            sprites.music_slider = sprites.off_slider
        elif self.music_sli.clicked and sounds.music_muted:
            sounds.toggle_music()
            sprites.music_slider = sprites.on_slider

def SetGUI(self):
    classic_GUI = GUI(self)
