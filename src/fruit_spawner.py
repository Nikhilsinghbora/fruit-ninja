"""Spawns fruit and bombs and moves them with gravity."""
import random
import time

from assets import FRUIT_IMAGES
from config import BOMB_CHANCE, BOMB_NAME, FRUIT_NAMES, FRUIT_SPAWN_SECONDS, GRAVITY
from drawing import overlay_image
from game_state import state

fruits = []
last_spawn_time = {"t": 0.0}

def spawn_fruit(frame):
    h, w = frame.shape[:2]
    name = BOMB_NAME if random.random() < BOMB_CHANCE else random.choice(FRUIT_NAMES)
    fruits.append({
        "name": name,
        "x": random.randint(100, w - 100),
        "y": float(h),                       # starts at the bottom of the screen
        "vx": random.uniform(-3, 3),         # sideways speed
        "vy": random.uniform(-18, -12),      # negative means upward
        "radius": FRUIT_IMAGES[name].shape[0] // 2,
    })

def update_fruits(frame):
    if state["over"]:
        return

    now = time.time()
    if now - last_spawn_time["t"] >= FRUIT_SPAWN_SECONDS:
        spawn_fruit(frame)
        last_spawn_time["t"] = now

    h = frame.shape[0]
    for fruit in fruits:
        fruit["x"] += fruit["vx"]
        fruit["y"] += fruit["vy"]
        fruit["vy"] += GRAVITY
    # Remove fruit once it has fallen below the bottom of the screen
    fruits[:] = [f for f in fruits if f["y"] - f["radius"] < h]

def draw_fruits(frame):
    for fruit in fruits:
        overlay_image(frame, FRUIT_IMAGES[fruit["name"]], int(fruit["x"]), int(fruit["y"]))
