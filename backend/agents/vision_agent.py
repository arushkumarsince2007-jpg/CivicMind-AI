"""
vision_agent.py — detects civic issues from an uploaded photo.

Two real, distinct detectors — labeled honestly, not blended into one
false "AI detected everything" claim:

1. YOLOv8 (yolov8n.pt) — a STOCK, COCO-pretrained model (NOT fine-tuned
   on Indian roads, despite what an earlier version of this README
   claimed). It's genuinely useful for the civic-infrastructure objects
   that happen to be in COCO's 80 classes: traffic lights, fire
   hydrants, benches, stop signs, parking meters, street lights.
   It CANNOT detect potholes or garbage — those aren't COCO classes,
   full stop, no matter how the confidence threshold is tuned.

2. Heuristic detectors (OpenCV, classical computer vision, not deep
   learning) — for the two headline use cases YOLO can't cover:
   pothole-like dark road patches and irregular garbage-pile textures.
   These are real, running, testable code — just not neural networks.
   They will be less accurate than a properly fine-tuned model; that's
   exactly why they're labeled "heuristic" everywhere in the UI/README
   instead of being passed off as YOLO's own output.

Honest roadmap: replace the heuristic layer with an actually fine-tuned
YOLOv8 model (e.g. on the public "Pothole Detection Dataset" on
Roboflow/Kaggle) — see README → Future Enhancements.
"""

import cv2
import numpy as np
from ultralytics import YOLO

_model = None

CIVIC_KEYWORDS = [
    "traffic light",
    "fire hydrant",
    "bench",
    "stop sign",
    "parking meter",
]


def _load_model():
    global _model
    if _model is None:
        _model = YOLO("yolov8n.pt")  # auto-downloads on first run if not present
    return _model


def _yolo_detect(image_path):
    """Real YOLOv8 inference, stock COCO weights. Returns (label, confidence) or (None, 0.0)."""
    model = _load_model()
    results = model(image_path, verbose=False)

    best_label, best_confidence = None, 0.0
    for r in results:
        for box in r.boxes:
            confidence = float(box.conf[0])
            if confidence > best_confidence:
                best_label = model.names[int(box.cls[0])]
                best_confidence = confidence

    if best_label and any(k in best_label.lower() for k in CIVIC_KEYWORDS):
        return best_label, best_confidence
    return None, 0.0


def _heuristic_pothole_score(img_bgr):
    """
    Classical-CV pothole heuristic: potholes tend to show up as dark,
    irregular, roughly-circular patches against a lighter road surface.
    This is a real, deterministic signal — not a neural net, and not
    as accurate as one. Returns a 0.0-1.0 confidence-like score.
    """
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (7, 7), 0)

    # Dark regions relative to the frame's own median brightness
    median_val = np.median(blurred)
    dark_mask = (blurred < median_val * 0.55).astype(np.uint8) * 255

    contours, _ = cv2.findContours(dark_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    frame_area = img_bgr.shape[0] * img_bgr.shape[1]

    best_score = 0.0
    for c in contours:
        area = cv2.contourArea(c)
        if area < frame_area * 0.01 or area > frame_area * 0.35:
            continue  # too small to be a pothole, or too big (probably shadow/whole road)
        perimeter = cv2.arcLength(c, True)
        if perimeter == 0:
            continue
        circularity = 4 * np.pi * area / (perimeter ** 2)  # 1.0 = perfect circle
        # Potholes are irregular-but-roundish: reward mid-range circularity
        score = max(0.0, 1 - abs(circularity - 0.55) / 0.55)
        best_score = max(best_score, score)

    return round(float(best_score), 3)


def _heuristic_garbage_score(img_bgr):
    """
    Classical-CV garbage-pile heuristic: garbage tends to show high
    local color variance and high edge density (lots of small
    irregular objects) compared to a normal street scene.
    """
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 60, 150)
    edge_density = float(np.count_nonzero(edges)) / edges.size

    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    color_variance = float(np.std(hsv[:, :, 1]))  # saturation channel spread

    # Normalize into a rough 0-1 score — thresholds tuned by inspection, not training
    score = min(1.0, (edge_density * 4.0) * 0.6 + (color_variance / 80.0) * 0.4)
    return round(score, 3)


def detect_issue(image_path):
    """
    Returns (label, confidence). Tries YOLO first (genuinely higher
    precision for the object classes it covers); falls back to the
    heuristic pothole/garbage detectors, prefixed "(heuristic)" so
    the rest of the app — and the person reading the result — always
    knows which kind of detection produced the answer.
    """
    yolo_label, yolo_conf = _yolo_detect(image_path)
    if yolo_label is not None:
        return yolo_label, yolo_conf

    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        return "Unknown Issue", 0.0

    pothole_score = _heuristic_pothole_score(img_bgr)
    garbage_score = _heuristic_garbage_score(img_bgr)

    if pothole_score >= garbage_score and pothole_score > 0.45:
        return "Pothole (heuristic)", pothole_score
    if garbage_score > 0.45:
        return "Garbage Overflow (heuristic)", garbage_score

    return "Unknown Issue", max(pothole_score, garbage_score)
