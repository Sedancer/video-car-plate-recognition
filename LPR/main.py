import os
from lpr_engine import process_video

VIDEO_DIR = "samples"
OUTPUT_DIR = "results"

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
    
    # Назва папки під кожне відео окремо
    video_output = os.path.join(OUTPUT_DIR, os.path.splitext(file)[0])
    process_video(file_path, video_output)

    processed.add(file_path)
