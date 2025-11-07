import cv2
from recognizer import recognize_plate
from utils import send_to_api
from datetime import datetime

def process_video(video_path, api_url):
    print("Start processing process_video")
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(fps) * 2  # кожні 2 секунди

    frame_num = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_num % frame_interval == 0:
            plate_text = recognize_plate(frame)
            if plate_text:
                timestamp = datetime.utcnow().isoformat()
                latitude, longitude = 50.45, 30.52  # заглушка
                send_to_api(api_url, plate_text, latitude, longitude, timestamp)

        frame_num += 1

    cap.release()