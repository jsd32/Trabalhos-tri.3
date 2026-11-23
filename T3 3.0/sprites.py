# IMPORTS ==========================
import pygame

# LOADS ============================
p_idle = pygame.image.load("img/player/idle.png")
p_inter = pygame.image.load("img/player/inter.png")
cat_sprite = pygame.image.load("img/cat.png")
flowers1 = pygame.image.load("img/flowers1.png")
flowers2 = pygame.image.load("img/flowers2.png")
floor = pygame.image.load("img/floor.png")
counter = pygame.image.load("img/table.png")
on_slider = pygame.image.load("img/GUI/on_slider.png")
off_slider = pygame.image.load("img/GUI/off_slider.png")
start_btn = pygame.image.load("img/GUI/BTN-play.png")
quit_btn = pygame.image.load("img/GUI/BTN-quit.png")
wall = pygame.image.load("img/wall.PNG")
wall_shad = pygame.image.load("img/wall_shadow.PNG")
wall_cor = pygame.image.load("img/wall_corner.PNG")
door = pygame.image.load("img/door.png")
off_box = pygame.image.load("img/off_box.png")
aramilla = pygame.image.load("img/items/aramilla.png")

music_slider = on_slider
coin = pygame.image.load("img/GUI/coin.png")
clock = pygame.image.load("img/GUI/clock.png")

# RE-SCALING =======================
p_idle = pygame.transform.scale(p_idle,(p_idle.get_width() * 2, p_idle.get_height() * 2))
p_inter = pygame.transform.scale(p_inter,(p_inter.get_width() * 2, p_inter.get_height() * 2))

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