import cv2
import easyocr
from ultralytics import YOLO
import os
import torch

# Use GPU if available
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'

# Load YOLO model for license plate detection
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models', 'yolov8_license_plate.pt')
if os.path.exists(MODEL_PATH):
    plate_model = YOLO(MODEL_PATH)
else:
    print("⚠️ Custom license plate model not found, using yolov8n.pt fallback")
    plate_model = YOLO('yolov8n.pt')

# OCR reader
reader = easyocr.Reader(['en'], gpu=torch.cuda.is_available())

def crop_plate_and_read(frame, bbox):
    x1, y1, x2, y2 = bbox
    plate_crop = frame[y1:y2, x1:x2]

    if plate_crop.size == 0:
        return "No Plate"

    try:
        # Preprocess: denoise + grayscale + threshold
        plate_crop = cv2.bilateralFilter(plate_crop, 11, 17, 17)
        gray_plate = cv2.cvtColor(plate_crop, cv2.COLOR_BGR2GRAY)
        thresh_plate = cv2.adaptiveThreshold(gray_plate, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                             cv2.THRESH_BINARY, 11, 2)

        # OCR
        text_results = reader.readtext(thresh_plate)
        if text_results:
            best_result = max(text_results, key=lambda t: t[2])
            print(f"[INFO] Detected Plate Text: {best_result[1]} (Confidence: {best_result[2]:.2f})")
            return best_result[1]
        else:
            return "No Plate"
    except Exception as e:
        print(f"[OCR ERROR] {e}")
        return "No Plate"

def detect_and_read_plate(frame, conf=0.3):
    try:
        results = plate_model.predict(frame, conf=conf, imgsz=640, device=DEVICE, verbose=False)
        detections = []

        for r in results:
            if r.boxes is None:
                continue
            print(f"[INFO] YOLO detected {len(r.boxes)} plate(s)")
            for box in r.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                score = float(box.conf[0])
                plate_text = crop_plate_and_read(frame, [x1, y1, x2, y2])
                detections.append({
                    "bbox": [x1, y1, x2, y2],
                    "plate_text": plate_text,
                    "confidence": score
                })

        if not detections:
            print("[INFO] No plates detected")
        return detections

    except Exception as e:
        print(f"[ERROR] detect_and_read_plate failed: {e}")
        return []
