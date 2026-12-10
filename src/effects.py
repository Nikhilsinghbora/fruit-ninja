"""Short-lived splash and explosion images shown where something was cut."""
import time

from assets import EFFECT_IMAGES
from config import EFFECT_SECONDS
from drawing import overlay_image

effects = []

def add_effect(image_name, x, y):
    effects.append({"image": EFFECT_IMAGES[image_name], "x": x, "y": y, "created": time.time()})

def draw_effects(frame):
    now = time.time()
    effects[:] = [e for e in effects if now - e["created"] < EFFECT_SECONDS]
    for e in effects:
        overlay_image(frame, e["image"], int(e["x"]), int(e["y"]))
