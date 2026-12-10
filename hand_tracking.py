
import cv2
import mediapipe as mp
import time
import math
from pathlib import Path

# ---------------- CONFIGURATION ----------------

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "hand_landmarker.task"

CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
MAX_HANDS = 2

SMOOTHING_ALPHA = 0.35
FPS_SMOOTHING = 0.15

# ---------------- MEDIAPIPE SETUP ----------------

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
    running_mode=RunningMode.VIDEO,
    num_hands=MAX_HANDS,
    min_hand_detection_confidence=0.6,
    min_hand_presence_confidence=0.6,
    min_tracking_confidence=0.6
)

CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17)
]

# ---------------- VISUAL DESIGN ----------------

BG_COLOR = (25, 20, 35)
PURPLE = (210, 100, 255)
GREEN = (80, 230, 130)
WHITE = (245, 245, 245)
RED = (80, 80, 255)
GRAY = (160, 160, 170)

# ---------------- TRACKING STATE ----------------

smoothed_points = {}
fps = 0.0
previous_time = time.perf_counter()

# ---------------- HELPER FUNCTIONS ----------------

def draw_panel(frame, x1, y1, x2, y2):
    overlay = frame.copy()
    cv2.rectangle(overlay, (x1, y1), (x2, y2), BG_COLOR, -1)
    cv2.addWeighted(overlay, 0.82, frame, 0.18, 0, frame)


def smooth_landmarks(hand_index, landmarks, width, height):
    global smoothed_points

    current_points = []

    for index, landmark in enumerate(landmarks):
        x = landmark.x * width
        y = landmark.y * height

        key = (hand_index, index)

        if key in smoothed_points:
            old_x, old_y = smoothed_points[key]

            x = (
                SMOOTHING_ALPHA * x
                + (1 - SMOOTHING_ALPHA) * old_x
            )

            y = (
                SMOOTHING_ALPHA * y
                + (1 - SMOOTHING_ALPHA) * old_y
            )

        smoothed_points[key] = (x, y)
        current_points.append((int(x), int(y)))

    return current_points


def draw_hand(frame, points):
    # Draw connections
    for start, end in CONNECTIONS:
        cv2.line(
            frame,
            points[start],
            points[end],
            PURPLE,
            3,
            cv2.LINE_AA
        )

    # Draw landmark points
    for index, point in enumerate(points):
        radius = 7 if index in [4, 8, 12, 16, 20] else 5

        cv2.circle(frame, point, radius, GREEN, -1, cv2.LINE_AA)
        cv2.circle(frame, point, radius + 2, WHITE, 1)

    # Highlight wrist
    cv2.circle(frame, points[0], 10, PURPLE, -1)


# ---------------- MAIN APPLICATION ----------------

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise RuntimeError("Unable to access webcam.")

camera.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)

print("GESTURA Enhanced Hand Tracking Started!")
print("Press Q to exit.")

try:
    with HandLandmarker.create_from_options(options) as landmarker:

        while True:
            success, frame = camera.read()

            if not success:
                break

            # Mirror camera for natural interaction
            frame = cv2.flip(frame, 1)

            height, width, _ = frame.shape

            # Calculate FPS
            current_time = time.perf_counter()
            delta = current_time - previous_time
            previous_time = current_time

            if delta > 0:
                instant_fps = 1.0 / delta
                fps = (
                    FPS_SMOOTHING * instant_fps
                    + (1 - FPS_SMOOTHING) * fps
                )

            # MediaPipe processing
            rgb_frame = cv2.cvtColor(
                frame, cv2.COLOR_BGR2RGB
            )

            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame
            )

            timestamp_ms = time.perf_counter_ns() // 1_000_000

            result = landmarker.detect_for_video(
                mp_image, timestamp_ms
            )

            hand_count = len(result.hand_landmarks)

            # Draw detected hands
            active_keys = set()

            for hand_index, landmarks in enumerate(
                result.hand_landmarks
            ):

                points = smooth_landmarks(
                    hand_index, landmarks, width, height
                )

                active_keys.add(hand_index)

                draw_hand(frame, points)

                hand_label = "Hand"

                if hand_index < len(result.handedness):
                    categories = result.handedness[hand_index]

                    if categories:
                        hand_label = categories[0].category_name

                cv2.putText(
                    frame,
                    hand_label,
                    (points[0][0] + 15, points[0][1] - 15),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.75,
                    GREEN,
                    2,
                    cv2.LINE_AA
                )

            # Remove stale smoothing data
            smoothed_points = {
                key: value
                for key, value in smoothed_points.items()
                if key[0] in active_keys
            }

            # ---------------- DASHBOARD HUD ----------------

            draw_panel(frame, 15, 15, 360, 145)

            cv2.putText(
                frame,
                "GESTURA",
                (30, 48),
                cv2.FONT_HERSHEY_DUPLEX,
                0.9,
                PURPLE,
                2
            )

            cv2.putText(
                frame,
                "AI HAND TRACKING",
                (30, 72),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.48,
                GRAY,
                1
            )

            cv2.putText(
                frame,
                f"FPS: {fps:.1f}",
                (30, 108),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                GREEN,
                2
            )

            cv2.putText(
                frame,
                f"HANDS: {hand_count}/{MAX_HANDS}",
                (30, 132),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                WHITE,
                1
            )

            # Tracking status
            status = "TRACKING ACTIVE" if hand_count else "SHOW YOUR HAND"

            status_color = GREEN if hand_count else RED

            draw_panel(frame, width - 260, 15, width - 15, 65)

            cv2.putText(
                frame,
                status,
                (width - 245, 47),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                status_color,
                2
            )

            # Footer
            draw_panel(frame, 15, height - 48, width - 15, height - 12)

            cv2.putText(
                frame,
                "Q: EXIT  |  AI VISION ENGINE  |  MEDIAPIPE TASKS",
                (30, height - 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.48,
                WHITE,
                1
            )

            cv2.imshow("GESTURA | Enhanced Hand Tracking", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

finally:
    camera.release()
    cv2.destroyAllWindows()
    print("GESTURA tracking stopped.")
