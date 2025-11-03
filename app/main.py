from fastapi import FastAPI, UploadFile, File
from PIL import Image
import pytesseract
import io

app = FastAPI(title="Ultra-Light OCR API")

@app.get("/")
def home():
    return {"message": "Tesseract OCR API is running!"}

@app.post("/ocr")
async def read_text(file: UploadFile = File(...)):
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes))
    text = pytesseract.image_to_string(image, lang="eng+ara")  # English + Arabic
    return {"text": text.strip()}
