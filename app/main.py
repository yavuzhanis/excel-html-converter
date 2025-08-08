# app/main.py
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from app.converter import convert_excel_to_html
import uuid
import os

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # güvenlik için prod ortamda sadece frontend adresi verilir
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
OUTPUT_DIR = "outputs"

# Klasörler yoksa oluştur
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.post("/convert/")
async def convert(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    input_path = os.path.join(UPLOAD_DIR, f"{file_id}.xlsx")
    output_path = os.path.join(OUTPUT_DIR, f"{file_id}.html")

    # Dosyayı diske yaz
    with open(input_path, "wb") as f:
        f.write(await file.read())

    # Excel -> HTML
    convert_excel_to_html(input_path, output_path)

    # HTML dosyasını geri döndür
    return FileResponse(path=output_path, filename="converted.html", media_type="text/html")
