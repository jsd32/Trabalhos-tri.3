import pygame
from pathlib import Path

# Supplied EXTRA_DECO assets only. Coordinates are pixel positions on the
# 480x384 virtual shop surface (not the outer window and not tile indices).
# The floor grid is approximately 40x42.7 virtual pixels per tile.
ASSET_DIR = Path("img/decor")
_cache = {}


def _load(name, scale):
    key = (name, scale)
    if key not in _cache:
        image = pygame.image.load(str(ASSET_DIR / name)).convert_alpha()
        _cache[key] = pygame.transform.scale(
            image, (image.get_width() * scale, image.get_height() * scale)
        )
    return _cache[key]


# Positions and sizes are estimated from the user's original reference image,
# relative to the top-left of the 480x384 shop surface. Sprites are uniformly
# integer-scaled; none are stretched or otherwise visually altered.
FLOOR_DECOR = [
    # Large rug, lower-centre; left edge around the second floor tile.
    ("carpet1.png", 6, (108, 276)),
    # Blue rug at the right, below the wooden counter.
    ("carpet2.png", 5, (288, 149)),
    # Chair against the left wall, near the upper seating area.
    ("chair.png", 3, (45, 101)),
    # Small table against the left wall, lower than the chair.
    ("mini_table.png", 4, (45, 177)),
]
WALL_DECOR = [
    # Wall clock near the upper middle-right.
    ("clock.png", 2, (140, 4)),
    # Horizontal picture above the shop, near the centre.
    ("picture_frame_1.png", 4, (178, 5)),
    # Narrow frame on the right wall.
    ("picture_frame_2.png", 3, (448, 104)),
]
FLOWER_DECOR = [
    # Flower display placed along the top of the lower table/counter.
    ("flower1.png", 2.5, (52, 157)),
    ("flower2.png", 3, (330, 108)),
    ("flower3.png", 3, (134, 243)),
    ("flower4.png", 3, (170, 253)),
    ("flower5.png", 3, (202, 260)),
]


def _draw_group(screen, entries):
    for filename, scale, position in entries:
        screen.blit(_load(filename, scale), position)


def draw_floor(screen):
    _draw_group(screen, FLOOR_DECOR)
    _draw_group(screen, WALL_DECOR)


def draw_flower_props(screen):
    _draw_group(screen, FLOWER_DECOR)
