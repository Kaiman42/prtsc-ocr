#!/usr/bin/env python3
"""
PrtSc OCR Script
Captures screenshot and performs OCR on it.
"""

import tempfile
import os
import pytesseract
from PIL import Image
import subprocess

def capture_screenshot():
    """Capture screenshot using spectacle with region selection."""
    img_path = tempfile.mktemp(suffix='.png')
    subprocess.run(['spectacle', '--region', '--output', img_path], check=True)
    return img_path

def perform_ocr(image_path):
    """Perform OCR on the image."""
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text

def main():
    img_path = None
    try:
        img_path = capture_screenshot()
        text = perform_ocr(img_path)
        # Copy to clipboard
        subprocess.run(['xclip', '-selection', 'clipboard'], input=text.encode(), check=True)
        # Notify user
        subprocess.run(['notify-send', 'PrtSc OCR', 'Texto copiado para a área de transferência.'], check=True)
    except Exception as e:
        # Log error silently or handle
        pass
    finally:
        if img_path and os.path.exists(img_path):
            os.unlink(img_path)

if __name__ == "__main__":
    main()