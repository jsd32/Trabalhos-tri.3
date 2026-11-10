# IMPORTS ==========================
import pygame


# HREFS ============================

p_idle = "img/player/idle.png" # idle & walking sprite
p_inter = "img/player/inter.png" # interacting sprite



# OTHER SETUPS =====================
cur_player = p_idle



# LOADS ============================
p_sprite = pygame.image.load(cur_player)
cat_sprite = pygame.image.load("img/cat.png")
flowers1 = pygame.image.load("img/flowers1.png")
flowers2 = pygame.image.load("img/flowers2.png")
floor = pygame.image.load("img/floor.png")
table = pygame.image.load("img/table.png")
on_slider = pygame.image.load("img/GUI/on_slider.png")
off_slider = pygame.image.load("img/GUI/off_slider.png")

music_slider = on_slider

# RE-SCALING =======================
p_sprite = pygame.transform.scale(p_sprite, (p_sprite.get_width() * 2, p_sprite.get_height() * 2))
#cat_sprite = pygame.transform.scale(cat_sprite, (cat_sprite.get_width() * 1.5, cat_sprite.get_height() * 1.5))
floor = pygame.transform.scale(floor, (floor.get_width() * 2, floor.get_height() * 1.75))
table = pygame.transform.scale(table, (table.get_width() * 3.5, table.get_height() * 3.5))
