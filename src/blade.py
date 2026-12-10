"""The blade: a trail of recent index-fingertip positions."""
import cv2
import numpy as np

from config import BLADE_TIP, TRAIL_LENGTH
from hand_tracker import latest

blade_trail = []
blade_state = {"last_result": None}


def blade_tracking(frame):
    result = latest["result"]

    # The callback can deliver the same result more than once; only add a point for a new result
    if result is blade_state["last_result"]:
        return
    blade_state["last_result"] = result

    if result is None or not result.hand_landmarks:
        blade_trail.clear()
        return

    tip = result.hand_landmarks[0][BLADE_TIP]
    x, y = int(tip.x * frame.shape[1]), int(tip.y * frame.shape[0])
    blade_trail.append((x, y))
    if len(blade_trail) > TRAIL_LENGTH:
        del blade_trail[0]

def draw_blade_trail(frame):
    for i in range(1, len(blade_trail)):
        # Older points (start of the list) are drawn thinner, so the trail fades
        thickness = max(1, int(8 * i / len(blade_trail)))
        cv2.line(frame, blade_trail[i - 1], blade_trail[i], (255, 255, 255), thickness)

def distance_to_segment(p, a, b):
    """Shortest distance from point p to the line segment a-b."""
    px, py = p
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    length_sq = dx * dx + dy * dy
    if length_sq == 0:
        return float(np.hypot(px - ax, py - ay))
    # Position of the closest point on the segment, clamped to its ends
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / length_sq))
    return float(np.hypot(px - (ax + t * dx), py - (ay + t * dy)))
