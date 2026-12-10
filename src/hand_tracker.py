"""MediaPipe hand tracking: detects hands and draws their 21 landmarks."""
import cv2
import mediapipe as mp

from config import MODEL_PATH

# Latest result from the async landmarker callback, read by the game loop
latest = {"result": None}


def get_timestamp_ms():
    return int(cv2.getTickCount() / cv2.getTickFrequency() * 1000)

def convert_frame_to_rgb(frame):
    return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

def on_result(result, output_image: mp.Image, timestamp_ms: int):
    latest["result"] = result
    print(f"Detected {len(result.hand_landmarks)} hand(s) at {timestamp_ms} ms")

def create_landmarker():
    options = mp.tasks.vision.HandLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=MODEL_PATH),
        running_mode=mp.tasks.vision.RunningMode.LIVE_STREAM,
        num_hands=2,
        result_callback=on_result,
    )
    return mp.tasks.vision.HandLandmarker.create_from_options(options)

def draw_landmarks(frame, result):
    if result is None:
        return
    h, w = frame.shape[:2]
    for hand in result.hand_landmarks:
        for idx, lm in enumerate(hand):
            x, y = int(lm.x * w), int(lm.y * h)
            cv2.circle(frame, (x, y), 6, (0, 255, 0), -1)
            cv2.circle(frame, (x, y), 6, (0, 0, 0), 1)
            cv2.putText(frame, str(idx), (x + 8, y - 8), cv2.FONT_HERSHEY_SIMPLEX,
                        0.4, (0, 255, 255), 1, cv2.LINE_AA)

def hand_tracking(frame, landmarker):
    # Async: automatically drops incoming camera frames when busy so results stay current
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=convert_frame_to_rgb(frame))
    landmarker.detect_async(mp_image, get_timestamp_ms())
    draw_landmarks(frame, latest["result"])
    return frame
