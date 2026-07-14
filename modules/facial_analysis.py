import cv2
import mediapipe as mp
import math
from modules import facial_metrics

mp_face_mesh = mp.solutions.face_mesh
mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=False,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

eye_contact_frames = 0
total_frames = 0
blink_counter = 0
blink_frames = 0
BLINK_THRESHOLD = 0.020
BLINK_CONSEC_FRAMES = 2

def distance(p1, p2):
    return math.sqrt(
        (p1.x - p2.x) ** 2 +
        (p1.y - p2.y) ** 2
    )

def detect_faces(frame):
    global eye_contact_frames
    global total_frames
    global blink_counter
    global blink_frames

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = mesh.process(rgb)
    h, w, _ = frame.shape
    face_count = 0

    if results.multi_face_landmarks:
        face_landmarks = results.multi_face_landmarks[0]
        face_count = 1

        # ------------------
        # Eye Contact
        # ------------------
        nose = face_landmarks.landmark[1]
        nose_x = int(nose.x * w)
        center_x = w // 2
        total_frames += 1

        if abs(nose_x - center_x) < 100:
            eye_contact_frames += 1
            cv2.putText(
                frame, "Eye Contact", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2
            )
        else:
            cv2.putText(
                frame, "Looking Away", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2
            )

        # ------------------
        # Head Orientation
        # ------------------
        if nose_x < center_x - 80:
            facial_metrics.head_orientation = "Left"
        elif nose_x > center_x + 80:
            facial_metrics.head_orientation = "Right"
        else:
            facial_metrics.head_orientation = "Center"

        # ------------------
        # Blink Detection
        # ------------------
        left_top = face_landmarks.landmark[159]
        left_bottom = face_landmarks.landmark[145]
        eye_opening = distance(left_top, left_bottom)

        if eye_opening < BLINK_THRESHOLD:
            blink_frames += 1
        else:
            if blink_frames >= BLINK_CONSEC_FRAMES:
                blink_counter += 1
            blink_frames = 0

        facial_metrics.total_blinks = blink_counter
        facial_metrics.blink_rate = blink_counter

    # ------------------
    # Eye Contact %
    # ------------------
    if total_frames > 0:
        facial_metrics.eye_contact = round(
            (eye_contact_frames / total_frames) * 100, 2
        )

    # ------------------
    # Engagement Score
    # ------------------
    facial_metrics.engagement_score = round(
        facial_metrics.eye_contact / 20, 2
    )

    # ------------------
    # Display Metrics
    # ------------------
    cv2.putText(
        frame, f"Eye Contact: {facial_metrics.eye_contact}%",
        (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2
    )
    cv2.putText(
        frame, f"Blinks: {facial_metrics.total_blinks}",
        (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2
    )
    cv2.putText(
        frame, f"Head: {facial_metrics.head_orientation}",
        (20, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2
    )

    return frame, face_count