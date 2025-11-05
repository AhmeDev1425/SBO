from fastapi import FastAPI, UploadFile, File
from PIL import Image
import pytesseract
import io
import speech_recognition as sr
import pyttsx3
import tempfile
import os
from fastapi.responses import FileResponse

app = FastAPI(title="OCR + Speech Recognition  APIs")

@app.get("/")
def home():
    return {"message": "API is running!"}

@app.post("/ocr")
async def read_text(file: UploadFile = File(...)):
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes))
    text = pytesseract.image_to_string(image, lang="eng+ara")  
    return {"text": text.strip()}

@app.post("/speech-to-text")
async def speech_to_text(file: UploadFile = File(...)):
    # Save audio file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
        content = await file.read()
        temp_audio.write(content)
        temp_audio_path = temp_audio.name

    # Initialize recognizer
    recognizer = sr.Recognizer()
    
    try:
        with sr.AudioFile(temp_audio_path) as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio)
            return {"text": text}
    finally:
        os.unlink(temp_audio_path)


@app.post("/text-to-speech")
async def text_to_speech(text: str):
    engine = pyttsx3.init()
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_audio:
        engine.save_to_file(text, temp_audio.name)
        engine.runAndWait()
        audio_path = temp_audio.name

    return FileResponse(
        audio_path,
        media_type="audio/mpeg",
        filename="speech.mp3"
    )
