"""Drawing helpers for the score, game-over text and transparent images."""
import cv2
import numpy as np

from config import BOMB_LIMIT


def overlay_image(frame, image, cx, cy):
    """Draw a BGRA image centered at (cx, cy), blending by its alpha channel.
    Parts outside the frame are clipped."""
    h, w = image.shape[:2]
    x1, y1 = cx - w // 2, cy - h // 2
    x2, y2 = x1 + w, y1 + h

    # Area of the frame that the image covers (clipped to the frame edges)
    fx1, fy1 = max(0, x1), max(0, y1)
    fx2, fy2 = min(frame.shape[1], x2), min(frame.shape[0], y2)
    if fx1 >= fx2 or fy1 >= fy2:
        return

    # Matching part of the image
    part = image[fy1 - y1:fy2 - y1, fx1 - x1:fx2 - x1]
    alpha = part[:, :, 3:4].astype(np.float32) / 255.0
    roi = frame[fy1:fy2, fx1:fx2].astype(np.float32)
    blended = alpha * part[:, :, :3] + (1.0 - alpha) * roi
    frame[fy1:fy2, fx1:fx2] = blended.astype(np.uint8)


def draw_score(frame, score):
    cv2.putText(frame, f"Score: {score['points']}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX,
                1.0, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(frame, f"Bombs: {score['bombs']}/{BOMB_LIMIT}", (10, 80), cv2.FONT_HERSHEY_SIMPLEX,
                1.0, (0, 0, 255), 2, cv2.LINE_AA)


def draw_game_over(frame, score):
    h, w = frame.shape[:2]
    cv2.putText(frame, "GAME OVER", (w // 2 - 200, h // 2 - 20), cv2.FONT_HERSHEY_SIMPLEX,
                2.0, (0, 0, 255), 4, cv2.LINE_AA)
    cv2.putText(frame, f"Final score: {score['points']}   Press Q to quit",
                (w // 2 - 260, h // 2 + 40), cv2.FONT_HERSHEY_SIMPLEX,
                1.0, (255, 255, 255), 2, cv2.LINE_AA)
