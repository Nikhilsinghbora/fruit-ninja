# Fruit Cutte

A Fruit Ninja style game you play with your hand. Your webcam tracks your index fingertip with MediaPipe, and you slice fruit by swiping your finger through it. Cut 3 bombs and the game is over.

Built with OpenCV and MediaPipe Hand Landmarker.

## Features

- Real-time hand tracking with MediaPipe (21 landmarks per hand)
- Your index fingertip works as the blade, with a fading trail
- Fruit spawns from the bottom of the screen and arcs under gravity
- Slicing needs a fast swipe, so slow movements don't count
- Splash effect on each cut fruit, explosion effect on each cut bomb
- Slicing sound
- Score for fruit, bomb counter, and game over after 3 bombs

## Requirements

- Python 3.14 (see `.python-version`)
- A webcam
- Python packages: `mediapipe`, `opencv-python`, `numpy`
- Optional, for sound: `aplay` (on Linux, part of `alsa-utils`). Without it the game still runs, just silently.

## Installation

Clone the repository and install the packages:

```bash
git clone https://github.com/Nikhilsinghbora/fruit-ninja.git
cd "fruit cutte"
pip install mediapipe opencv-python numpy
```

If you use [uv](https://docs.astral.sh/uv/), run `uv sync` and then `uv pip install mediapipe opencv-python numpy`.

## How to play

Run the game from the `src` folder:

```bash
cd src
python game.py
```

A window opens showing your webcam feed.

- Hold your hand in front of the camera. Your index fingertip leaves a white trail.
- Swipe quickly through a fruit to cut it. Each fruit adds 1 point.
- Avoid the bombs. Each bomb you cut adds to the bomb counter.
- Cut 3 bombs and the game ends.
- Press **Q** at any time to quit.

## Project structure

```
fruit cutte/
├── README.md
├── pyproject.toml
└── src/
    ├── game.py            # Entry point and main loop
    ├── config.py          # All settings: speeds, bomb chance, fruit size, paths
    ├── hand_tracker.py    # MediaPipe hand detection and landmark drawing
    ├── blade.py           # Fingertip trail and distance check
    ├── slicing.py         # Decides what was cut, updates score and game over
    ├── fruit_spawner.py   # Spawns fruit and bombs, applies gravity
    ├── effects.py         # Splash and explosion effects
    ├── sound.py           # Generates and plays the slicing sound
    ├── drawing.py         # Transparent image overlay, score and game-over text
    ├── assets.py          # Loads images once at startup
    ├── game_state.py      # Shared score and game-over flag
    ├── hand_landmarker.task  # MediaPipe hand model
    └── assets/            # Fruit, bomb, splash and explosion images
```

## Tuning

Most settings are in `src/config.py`:

| Setting | What it changes |
|---|---|
| `SLICE_SPEED` | How fast a swipe must be to count as a cut. Lower it if fast swipes don't count. |
| `BOMB_CHANCE` | Chance that a new object is a bomb (0.2 = 20%) |
| `BOMB_LIMIT` | Number of bombs that ends the game |
| `FRUIT_SCALE` | Size of the fruit images |
| `FRUIT_SPAWN_SECONDS` | Time between new fruit |
| `GRAVITY` | How strongly fruit falls back down |

## How it works

1. `hand_tracker.py` runs MediaPipe Hand Landmarker on each webcam frame in live-stream mode.
2. `blade.py` stores the last 15 positions of landmark 8 (the index fingertip) as the blade trail.
3. `fruit_spawner.py` adds a fruit or bomb every 1.5 seconds and moves it with gravity.
4. `slicing.py` counts a cut when a fast trail segment passes through a fruit's radius.
5. `game.py` draws everything onto the frame and shows it.

## Credits

- Fruit, bomb, splash and explosion images come from a Fruit Ninja asset pack included in this project. Check that pack's license before reusing these images outside this project.
- Hand tracking uses the [MediaPipe](https://developers.google.com/mediapipe) Hand Landmarker model.
