import webbrowser
import cv2
import os
import base64
import numpy as np
from flask import Flask, request, jsonify, Response, render_template
from ultralytics import YOLO
from ocr import detect_and_read_plate 

# Flask setup
app = Flask(__name__, static_folder='../static', template_folder='../frontend')

# YOLO model load
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../models/traffic_violation_yolov8.pt')
model = YOLO(MODEL_PATH) if os.path.exists(MODEL_PATH) else YOLO('yolov8n.pt')
DETECTION_CLASSES = ["No Helmet", "No Mask", "Red Light Jump", "No Parking"]

# Set device (use GPU if available)
DEVICE = 'cuda' if cv2.cuda.getCudaEnabledDeviceCount() > 0 else 'cpu'

# IP Webcam stream
camera_url = "http://10.36.115.253:8080/video"
cap = cv2.VideoCapture(camera_url)

if not cap.isOpened():
    print("❌ Error: Could not open video stream.")
    exit()

# Config toggle
ALWAYS_DETECT_PLATES = True  # ✅ Set to True to always detect plates

def encode_image_to_base64(img):
    _, buffer = cv2.imencode('.jpg', img)
    return base64.b64encode(buffer).decode('utf-8')

def detect_violations_from_frame(frame, conf=0.45):
    results = model.predict(frame, conf=conf, imgsz=480, device=DEVICE, verbose=False)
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
                        (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    # ✅ Always run plate detection or based on toggle
    plate_detections = []
    if detections or ALWAYS_DETECT_PLATES:
        plate_detections = detect_and_read_plate(frame)
        for plate in plate_detections:
            x1, y1, x2, y2 = plate['bbox']
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(annotated_frame, f"Plate: {plate['plate_text']}", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    return {
        "detections": detections,
        "annotated_frame": annotated_frame,
        "plates": plate_detections
    }

def generate_stream():
    frame_skip = 3
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        if frame_count % frame_skip != 0:
            continue

        # ✅ Resize with aspect ratio preserved
        height, width = frame.shape[:2]
        new_width = 640
        new_height = int((new_width / width) * height)
        frame_resized = cv2.resize(frame, (new_width, new_height))

        result = detect_violations_from_frame(frame_resized)
        annotated = result['annotated_frame']
        frame_base64 = encode_image_to_base64(annotated)
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + base64.b64decode(frame_base64) + b'\r\n')

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/video_feed')
def video_feed():
    return Response(generate_stream(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/upload', methods=['POST'])
def upload_image():
    file = request.files.get('image')
    if not file:
        return jsonify({'error': 'No image uploaded'}), 400

    try:
        np_img = np.frombuffer(file.read(), np.uint8)
        frame = cv2.imdecode(np_img, cv2.IMREAD_COLOR)
        result = detect_violations_from_frame(frame)

        return jsonify({
            'violations': result['detections'],
            'plates': result['plates']
        })

    except Exception as e:
        print(f"[ERROR] Upload failed: {e}")
        return jsonify({'error': 'Failed to process image'}), 500

if __name__ == '__main__':
    webbrowser.open('http://127.0.0.1:8080/', new=2)
    app.run(host='0.0.0.0', port=8080, threaded=True)
