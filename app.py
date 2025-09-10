import easyocr
import cv2
import numpy as np
import os
import pyzxing

# ✅ Set image path
IMAGE_PATH = r"images\img.jpg"

# ✅ Enhance contrast
def enhance_contrast(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    return cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)

# ✅ OCR with EasyOCR
def extract_text_from_image(img):
    reader = easyocr.Reader(['en'], gpu=False)
    return reader.readtext(img)

# ✅ Barcode & QR detection using pyzxing
def extract_barcode_data(image_path):
    os.environ["ZXING_JAR_PATH"] = r"C:\Users\Rambabu\OneDrive\Desktop\Projects\parcel_scanner_web\zxing\zxing.jar"
    reader = pyzxing.BarCodeReader()
    raw = reader.decode(image_path)

    clean = []
    for r in raw:
        value = r.get("parsed", "")
        format_ = r.get("format", "")
        if isinstance(value, bytes):
            value = value.decode()
        if isinstance(format_, bytes):
            format_ = format_.decode()
        clean.append((format_, value))
    return clean

# ✅ Pretty printing
def print_text_results(title, results):
    print(f"\n--- {title} ---")
    for _, text, conf in results:
        if conf > 0.5:
            print(f"{text.strip()} (conf: {conf:.2f})")

def print_barcode_results(barcodes):
    print("\n--- Barcode/QR Code Data ---")
    if not barcodes:
        print("UNKNOWN: UNKNOWN")
    else:
        for fmt, val in barcodes:
            print(f"{fmt}: {val}")

# ✅ Main execution
if __name__ == "__main__":
    raw_img = cv2.imread(IMAGE_PATH)
    enhanced_img = enhance_contrast(IMAGE_PATH)

    raw_text = extract_text_from_image(raw_img)
    enhanced_text = extract_text_from_image(enhanced_img)

    print_text_results("Raw Image Text", raw_text)
    print_text_results("Enhanced Image Text", enhanced_text)

    barcode_results = extract_barcode_data(IMAGE_PATH)
    print_barcode_results(barcode_results)
