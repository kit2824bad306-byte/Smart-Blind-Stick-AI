from ultralytics import YOLO

# Load pretrained YOLO model
model = YOLO("yolov8n.pt")


def detect_objects(frame):

    results = model(frame, verbose=False)

    detected_objects = []

    for result in results:

        for box in result.boxes:

            confidence = float(box.conf[0])

            if confidence > 0.50:

                class_id = int(box.cls[0])

                object_name = model.names[class_id]

                x1, y1, x2, y2 = map(
                    int, box.xyxy[0]
                )

                detected_objects.append({
                    "name": object_name,
                    "confidence": confidence,
                    "box": (x1, y1, x2, y2)
                })

    return detected_objects