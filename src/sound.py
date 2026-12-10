"""The slicing sound: generated once as a WAV file, then played with aplay (Linux)."""
import shutil
import subprocess
import wave as wave_lib

import numpy as np

APLAY = shutil.which("aplay")

def make_slice_sound(path):
    """Create a short 'swish' sound file once, using numpy (no extra audio library needed)."""
    import os
    if os.path.exists(path):
        return
    rate = 44100
    t = np.linspace(0, 0.2, int(rate * 0.2), endpoint=False)
    freq = np.linspace(900, 200, t.size)                  # pitch drops during the sound
    phase = 2 * np.pi * np.cumsum(freq) / rate
    wave = np.sin(phase) * np.exp(-t * 18) * 0.6          # fades out quickly
    samples = (wave * 32767).astype(np.int16)
    with wave_lib.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes(samples.tobytes())

def play_slice_sound(path):
    if APLAY is None:
        return
    # Runs in the background so the game does not wait for the sound to finish
    subprocess.Popen([APLAY, "-q", path],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
