import os

# All paths are relative to this src/ folder
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(SRC_DIR, "hand_landmarker.task")
ASSET_DIR = os.path.join(SRC_DIR, "assets")
SLICE_SOUND_PATH = os.path.join(ASSET_DIR, "slice.wav")

# Blade (index fingertip trail)
BLADE_TIP = 8          # MediaPipe landmark 8 = index fingertip
TRAIL_LENGTH = 15      # how many recent points make up the trail
SLICE_SPEED = 20       # minimum blade movement (pixels between trail points) to count as a slice

# Fruit and bombs
FRUIT_NAMES = ["apple", "banana", "coconut", "orange", "pineapple", "watermelon"]
FRUIT_SCALE = 2.0          # make the fruit this many times bigger
BOMB_NAME = "bomb"
BOMB_CHANCE = 0.2          # chance that a new object is a bomb instead of a fruit
BOMB_LIMIT = 3             # cutting this many bombs ends the game
FRUIT_SPAWN_SECONDS = 1.5  # time between new fruit
GRAVITY = 0.5              # pulls the fruit back down each frame

# Effects
EFFECT_SECONDS = 0.4       # how long a splash or explosion stays on screen
