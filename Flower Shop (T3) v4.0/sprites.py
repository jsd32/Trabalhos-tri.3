# IMPORTS ==========================
import pygame
from logging_config import logger


def load_image(path):
    try:
        return pygame.image.load(path)
    except (pygame.error, FileNotFoundError):
        logger.exception("Failed to load image asset: %s", path)
        raise

# LOADS ============================
p_idle = load_image("img/player/idle.png")
p_inter = load_image("img/player/inter.png")
cat_sprite = load_image("img/cat.png")
flowers1 = load_image("img/flowers1.png")
flowers2 = load_image("img/flowers2.png")
floor = load_image("img/floor.png")
counter = load_image("img/table.png")
on_slider = load_image("img/GUI/on_slider.png")
off_slider = load_image("img/GUI/off_slider.png")
start_btn = load_image("img/GUI/BTN-play.png")
quit_btn = load_image("img/GUI/BTN-quit.png")
wall = load_image("img/wall.PNG")
wall_shad = load_image("img/wall_shadow.PNG")
wall_cor = load_image("img/wall_corner.PNG")
door = load_image("img/door.png")
off_box = load_image("img/off_box.png")
aramilla = load_image("img/items/aramilla.png")

music_slider = on_slider
coin = load_image("img/GUI/coin.png")
clock = load_image("img/GUI/clock.png")

# RE-SCALING =======================
p_idle = pygame.transform.scale(p_idle,(p_idle.get_width() * 1.39, p_idle.get_height() * 1.39))
p_inter = pygame.transform.scale(p_inter,(p_inter.get_width() * 1.39, p_inter.get_height() * 1.39))

floor = pygame.transform.scale(floor, (floor.get_width() * 2, floor.get_height() * 1.75))
counter = pygame.transform.scale(counter, (counter.get_width() * 3.5, counter.get_height() * 3.5))
wall = pygame.transform.scale(wall, (wall.get_width() * 3.5, wall.get_height() * 3.5))
wall_shad = pygame.transform.scale(wall_shad, (wall_shad.get_width() * 3.5, wall_shad.get_height() * 3.5))
wall_cor = pygame.transform.scale(wall_cor, (wall_cor.get_width() * 3, wall_cor.get_height() * 3))
door = pygame.transform.scale(door, (door.get_width() * 2, door.get_height() * 2))
off_box = pygame.transform.scale(off_box, (off_box.get_width() * 3, off_box.get_height() * 3))

aramilla = pygame.transform.scale(aramilla, (aramilla.get_width()*2, aramilla.get_height()*2))
coin = pygame.transform.scale(coin, (coin.get_width()*2, coin.get_height()*2))
clock = pygame.transform.scale(clock, (clock.get_width()*2, clock.get_height()*2))