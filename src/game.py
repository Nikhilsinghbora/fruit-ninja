"""Entry point: run with `python game.py`. Press Q to quit."""
import cv2

from blade import blade_tracking, draw_blade_trail
from config import SLICE_SOUND_PATH
from drawing import draw_game_over, draw_score
from effects import draw_effects
from fruit_spawner import draw_fruits, update_fruits
from game_state import score, state
from hand_tracker import create_landmarker, hand_tracking
from slicing import slice_fruits
from sound import make_slice_sound


def main():
    make_slice_sound(SLICE_SOUND_PATH)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise Exception("Could not open video device")

    try:
        with create_landmarker() as landmarker:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break

                frame = hand_tracking(frame, landmarker)
                blade_tracking(frame)
                draw_blade_trail(frame)
                update_fruits(frame)
                slice_fruits()
                draw_fruits(frame)
                draw_effects(frame)
                draw_score(frame, score)
                if state["over"]:
                    draw_game_over(frame, score)
                cv2.imshow("Hand Tracking", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
