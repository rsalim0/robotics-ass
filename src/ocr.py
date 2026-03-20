import cv2
import pytesseract
import re
import platform
import shutil
from glob import glob

# Configure Tesseract binary path for each platform.
if platform.system() == "Windows":
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
else:
    detected_tesseract = shutil.which("tesseract")
    if detected_tesseract:
        pytesseract.pytesseract.tesseract_cmd = detected_tesseract
    elif platform.system() == "Darwin":
        cellar_candidates = sorted(glob("/usr/local/Cellar/tesseract/*/bin/tesseract"))
        if cellar_candidates:
            pytesseract.pytesseract.tesseract_cmd = cellar_candidates[-1]


def preprocess_for_ocr(plate_img):
    gray = cv2.cvtColor(plate_img, cv2.COLOR_BGR2GRAY)
    gray = cv2.bilateralFilter(gray, 9, 75, 75)
    thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    return thresh


def clean_text(text: str) -> str:
    text = text.upper().strip()
    text = re.sub(r"[^A-Z0-9]", "", text)
    return text


def read_plate_text(plate_img):
    processed = preprocess_for_ocr(plate_img)

    config = r'--oem 3 --psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    raw_text = pytesseract.image_to_string(processed, config=config)
    text = clean_text(raw_text)

    return text, processed