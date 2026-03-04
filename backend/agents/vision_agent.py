from ultralytics import YOLO
import os

# Load lightweight model
model = YOLO("yolov8n.pt")

# Allowed civic-related keywords
CIVIC_KEYWORDS = [
    "pothole",
    "traffic light",
    "fire hydrant",
    "bench",
    "stop sign",
    "parking meter",
    "street light"
]

def detect_issue(image_path):
    results = model(image_path)

    best_label = None
    best_confidence = 0.0

    for r in results:
        for box in r.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            label = model.names[class_id]

            # Keep highest confidence detection
            if confidence > best_confidence:
                best_label = label
                best_confidence = confidence

    if best_label is None:
        return "Unknown Issue", 0.0

    # Basic civic validation
    is_civic = any(keyword in best_label.lower() for keyword in CIVIC_KEYWORDS)

    if not is_civic:
        return "Non-Civic Object Detected", best_confidence

    return best_label, best_confidence