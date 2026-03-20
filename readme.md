# ANPR Project

Automatic Number Plate Recognition (ANPR) system that processes live webcam frames through:

**Detection -> Alignment -> OCR -> Validation -> Temporal confirmation -> Save**

## What It Does

- Captures frames from a webcam feed
- Detects a probable number plate region
- Aligns/crops the plate with perspective correction
- Runs OCR with Tesseract
- Validates OCR output with regex plate patterns
- Confirms repeated observations before accepting a result
- Stores confirmed plates in `data/plates.csv`
- Saves captured plate images in `data/captures/`

## Project Structure

```text
anpr-project/
├── readme.md
├── requirements.txt
├── src/
│   ├── camera.py
│   ├── detect.py
│   ├── align.py
│   ├── ocr.py
│   ├── validate.py
│   ├── temporal.py
│   ├── storage.py
│   └── main.py
├── data/
│   ├── plates.csv
│   └── captures/
└── screenshots/
    ├── detection.png
    ├── alignment.png
    └── ocr.png
```

## Requirements

- Python 3.9+ (recommended)
- Webcam
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/mahingaRodin/anpr-project
   cd anpr-project
   ```

2. Install Python dependencies:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

3. Install Tesseract OCR:

   - macOS (Homebrew):
     ```bash
     brew install tesseract
     ```
   - Ubuntu/Debian:
     ```bash
     sudo apt-get update
     sudo apt-get install -y tesseract-ocr
     ```
   - Windows:
     - Install from UB Mannheim or official builds.
     - Ensure `tesseract.exe` is in PATH, or configure path in `src/ocr.py`.

## Run

```bash
python3 src/main.py
```

In the app window:
- Press `s` to save screenshots
- Press `q` to quit

## Output

- Confirmed plate records are appended to `data/plates.csv`
- Captured aligned plate images are saved under `data/captures/`

## Supported Plate Formats

Validation rules are in `src/validate.py` under `PLATE_PATTERNS`.

Current patterns:
- `^[A-Z]{3}[0-9]{3}[A-Z]?$` (example: `RAB123A` or `RAB123`)
- `^[A-Z]{2}[0-9]{3}[A-Z]{2}$` (example: `RA123BC`)

Add new regional formats by appending regex entries to `PLATE_PATTERNS`.

## Troubleshooting

- **`TesseractNotFoundError`**: install Tesseract and verify it is available in your PATH.
- **No webcam feed**: check camera permissions for terminal/IDE.
- **Poor OCR quality**: improve lighting, reduce motion blur, or increase plate visibility.

## Screenshots

### Plate Detection
![Plate Detection](screenshots/detection.png)

### Plate Alignment (Captured Plate)
![Aligned Plate](screenshots/alignment.png)

### OCR Pre-processing
![OCR Process](screenshots/ocr.png)