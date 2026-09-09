# IMPORTS ==========================
import pygame

# HREFS ============================

om_stand = "img/omori_stand.png"



# OTHER SETUPS =====================
cur_omori = om_stand



# LOADS ============================
om_sprite = pygame.image.load(cur_omori)
cat_sprite = pygame.image.load("img/cat.png")



# RE-SCALING =======================
om_sprite = pygame.transform.scale(om_sprite, (om_sprite.get_width() * 3, om_sprite.get_height() * 3))
cat_sprite = pygame.transform.scale(cat_sprite, (cat_sprite.get_width() * 1.5, cat_sprite.get_height() * 1.5))
