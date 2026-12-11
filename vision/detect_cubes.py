from __future__ import annotations
import cv2
import numpy as np

# HSV intervals are starter values. Tune them for your lighting and rendered colours.
COLOR_RANGES = {
    "blue":  ((90,  80,  50), (135, 255, 255)),
    "green": ((35,  60,  40), (90,  255, 255)),
    "red1":  ((0,   80,  50), (12,  255, 255)),
    "red2":  ((168, 80,  50), (180, 255, 255)),
}


def detect_cubes(image, min_area=120):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    detections = []

    for color, (lower, upper) in COLOR_RANGES.items():
        mask = cv2.inRange(hsv, np.array(lower), np.array(upper))
        if color == "red1":
            lower2, upper2 = COLOR_RANGES["red2"]
            mask |= cv2.inRange(hsv, np.array(lower2), np.array(upper2))
        if color == "red2":
            continue

        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            area = cv2.contourArea(contour)
            if area < min_area:
                continue
            x, y, w, h = cv2.boundingRect(contour)
            detections.append({
                "color": color,
                "pixel": (int(x + w / 2), int(y + h / 2)),
                "bbox": (int(x), int(y), int(w), int(h)),
                "area": float(area),
            })

    return detections


def draw_detections(image, detections):
    output = image.copy()
    for item in detections:
        x, y, w, h = item["bbox"]
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(output, item["color"], (x, max(15, y - 5)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    return output
