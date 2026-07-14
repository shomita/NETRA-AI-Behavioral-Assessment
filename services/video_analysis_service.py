import cv2

def analyze_video(
    video_path
):

    cap = cv2.VideoCapture(
        video_path
    )

    total_frames = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        total_frames += 1

    cap.release()

    return {
        "frames": total_frames
    }