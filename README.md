sudo apt install tesseract-ocr -y
sudo apt install libtesseract-dev -y

pip install pytesseract pillow fastapi uvicorn

pip install python-multipart
uvicorn main:app --reload
