import cv2
from ultralytics import YOLO
import os

# Load YOLO traffic violation model
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models', 'traffic_violation_yolov8.pt')
model = YOLO(MODEL_PATH) if os.path.exists(MODEL_PATH) else YOLO('yolov8n.pt')

# Classes for violation detection
DETECTION_CLASSES = ["No Helmet", "No Mask", "Red Light Jump", "No Parking"]

def detect_violations_from_frame(frame, conf=0.45):
    """
    Detect traffic violations in a single frame using YOLOv8.
    Returns:
        {
            'detections': [{'label': str, 'confidence': float, 'bbox': [x1, y1, x2, y2]}],
            'annotated_frame': frame_with_boxes
        }
    """
    results = model.predict(frame, conf=conf, imgsz=640, device='cpu', verbose=False)

    detections = []
    annotated_frame = frame.copy()

    for r in results:
        if r.boxes is None:
            continue
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf_score = float(box.conf[0])
            cls_id = int(box.cls[0])
            label = model.names.get(cls_id, f"Class {cls_id}")

            if label in DETECTION_CLASSES:
                detections.append({
                    "label": label,
                    "confidence": conf_score,
                    "bbox": [x1, y1, x2, y2]
                })

            color = (0, 0, 255) if label in DETECTION_CLASSES else (0, 255, 0)
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(annotated_frame, f"{label} {conf_score:.2f}",
                        (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                        0.6, color, 2)

    return {"detections": detections, "annotated_frame": annotated_frame}
