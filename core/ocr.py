import pytesseract
import cv2
import numpy as np
import os

def extract_text(image_path: str) -> str:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(image_path)

    h, w, _ = img.shape

    # ⚠️ CROP AREA (AKAN KITA LIHAT)
    h, w = img.shape[:2]

    # Fokus ke tengah-atas layar (notif fish)
    x1 = int(w * 0.32)
    x2 = int(w * 0.67)

    y1 = int(h * 0.18)   # 🔼 NAIK
    y2 = int(h * 0.47)   # 🔼 NAIK

    roi = img[y1:y2, x1:x2]
    # SAVE DEBUG IMAGE
    os.makedirs("debug", exist_ok=True)
    cv2.imwrite("debug/roi_raw.png", roi)

    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    gray = cv2.bitwise_not(gray)

    _, thresh = cv2.threshold(gray, 180, 255, cv2.THRESH_BINARY)

    cv2.imwrite("debug/roi_thresh.png", thresh)

    config = "--psm 6"
    text = pytesseract.image_to_string(thresh, config=config)

    return text.strip()
