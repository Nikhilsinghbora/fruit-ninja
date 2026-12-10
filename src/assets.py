"""Loads the fruit and effect images once at startup."""
import os

import cv2

from config import ASSET_DIR, BOMB_NAME, FRUIT_NAMES, FRUIT_SCALE


def load_image(filename, scale=1.0):
    """Load an image with its transparency channel, scaled by `scale`."""
    image = cv2.imread(os.path.join(ASSET_DIR, filename), cv2.IMREAD_UNCHANGED)
    if scale != 1.0:
        image = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    return image


FRUIT_IMAGES = {
    name: load_image(f"{name}_small.png", FRUIT_SCALE)
    for name in FRUIT_NAMES + [BOMB_NAME]
}

EFFECT_IMAGES = {
    "splash": load_image("splash_red_small.png", 1.0),
    "explosion": load_image("explosion_small.png", 0.5),
}
