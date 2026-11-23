import pygame
pygame.mixer.init()

def play_bg_music():
    pygame.mixer.music.load("img/other/background_music.mp3")
    pygame.mixer.music.play(-1, 0.0, 1500)
    pygame.mixer.music.set_volume(0.1)
    global music_muted
    music_muted = False

def btn_sound():
    sound = pygame.mixer.Sound("img/other/start_button.wav")
    sound.set_volume(0.2)
    sound.play()

def toggle_music():
    global music_muted

    if music_muted:
        pygame.mixer.music.unpause()
        music_muted = False
    else:
        pygame.mixer.music.pause()
        music_muted = True