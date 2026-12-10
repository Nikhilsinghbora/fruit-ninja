"""Decides which fruit the blade cut, and updates the score and effects."""
import numpy as np

from blade import blade_trail, distance_to_segment
from config import BOMB_LIMIT, BOMB_NAME, SLICE_SOUND_PATH, SLICE_SPEED
from effects import add_effect
from fruit_spawner import fruits
from game_state import score, state
from sound import play_slice_sound

def slice_fruits():
    """Remove fruit the blade cut through fast enough, and update the score."""
    if state["over"] or len(blade_trail) < 2:
        return
    remaining = []
    for fruit in fruits:
        center = (fruit["x"], fruit["y"])
        cut = False
        for i in range(1, len(blade_trail)):
            a, b = blade_trail[i - 1], blade_trail[i]
            moved = np.hypot(b[0] - a[0], b[1] - a[1])
            if moved >= SLICE_SPEED and distance_to_segment(center, a, b) <= fruit["radius"]:
                cut = True
                break
        if not cut:
            remaining.append(fruit)
            continue

        play_slice_sound(SLICE_SOUND_PATH)
        if fruit["name"] == BOMB_NAME:
            score["bombs"] += 1
            add_effect("explosion", fruit["x"], fruit["y"])
        else:
            score["points"] += 1
            add_effect("splash", fruit["x"], fruit["y"])
    fruits[:] = remaining

    if score["bombs"] >= BOMB_LIMIT:
        state["over"] = True
