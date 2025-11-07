import cv2
import easyocr
import os
import json
from ultralytics import YOLO
from datetime import datetime

model = YOLO("yolov8n.pt")
reader = easyocr.Reader(["en"], gpu=False)

def process_video(video_path, output_dir):
    print("Saving to:", output_dir)
    print("Full path:", os.path.abspath(output_dir))

    os.makedirs(output_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    frame_id = 0
    results = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_id += 1
        if frame_id % 10 != 0:
            continue

        detections = model(frame)[0]

        for det in detections.boxes.data:
            x1, y1, x2, y2, conf, cls = map(int, det.tolist())

            # Обвести рамку
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # OCR
            crop = frame[y1:y2, x1:x2]
            result = reader.readtext(crop)

            if result:
                text = result[0][1].strip()

                # Додати текст до кадру
                cv2.putText(frame, text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0, 255, 0), 2)

                timestamp = datetime.utcnow().isoformat()
                filename = f"frame_{frame_id:04d}_{text}.jpg"
                path = os.path.join(output_dir, filename)
                cv2.imwrite(path, frame)

                results.append({
                    "frame_id": frame_id,
                    "plate": text,
                    "timestamp": timestamp,
                    "image": path
                })

    cap.release()

    if results:
        with open(os.path.join(output_dir, "results.json"), "w") as f:
            json.dump(results, f, indent=2)
    else:
        print("⚠️ No plates detected in video:", video_path)
