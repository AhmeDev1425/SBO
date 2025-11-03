
### First Assignment

# OCR API with FastAPI and Tesseract

## Installation

Install Tesseract and required dependencies:
```bash
sudo apt install tesseract-ocr -y
sudo apt install libtesseract-dev -y
```

Install Python packages:
```bash
pip install pytesseract pillow fastapi uvicorn python-multipart
```

## Running the API

Start the FastAPI server with hot reload:
```bash
uvicorn main:app --reload
```

## Example Screenshots

OCR API in action:

![API Interface](image.png)

![OCR Code](image-1.png)