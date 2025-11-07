import os
from video_parser import process_video

VIDEO_DIR = "samples"
API_URL = "http://api:8000/observations"

def is_video_file(name: str) -> bool:
    return name.lower().endswith((".mp4", ".mov", ".avi"))

processed = set()

for file in sorted(os.listdir(VIDEO_DIR)):
    if not is_video_file(file):
        continue

    file_path = os.path.join(VIDEO_DIR, file)
    if file_path in processed:
        continue

    print(f"Processing {file_path}")
    process_video(file_path, API_URL)
    processed.add(file_path)

PROCESSED_FILE = "processed.log"

if os.path.exists(PROCESSED_FILE):
    with open(PROCESSED_FILE, "r") as f:
        processed = set(f.read().splitlines())
else:
    processed = set()

for file in sorted(os.listdir(VIDEO_DIR)):
    if not is_video_file(file):
        continue

    file_path = os.path.join(VIDEO_DIR, file)
    if file_path in processed:
        continue

    print(f"Processing {file_path}")
    process_video(file_path, API_URL)

    with open(PROCESSED_FILE, "a") as f:
        f.write(file_path + "\n")
