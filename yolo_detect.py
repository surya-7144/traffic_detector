from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

def detect_traffic(video_path):
    cap = cv2.VideoCapture(video_path)

    total_count = 0
    frame_no = 0

    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        frame_no += 1

        if frame_no % 30 != 0:
            continue

        results = model(frame)

        count = 0

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])

                if cls in [2, 3, 5, 7]:
                    count += 1

        total_count += count

    cap.release()

    avg = total_count // max(frame_no // 30, 1)

    if avg < 5:
        return "Traffic is Low"

    elif avg < 15:
        return "Traffic is Medium"

    else:
        return "Traffic is High"