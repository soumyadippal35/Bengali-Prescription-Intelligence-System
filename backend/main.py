from __future__ import annotations

import base64
import io
import os
from pathlib import Path
from typing import Annotated, Literal

import numpy as np
import pytesseract
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError
from pydantic import BaseModel, Field

from backend.core import process_ocr_text
from utils.image_processing import preprocess_image

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "data" / "medicine_dataset.csv"
TESSERACT = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
if TESSERACT.exists():
    pytesseract.pytesseract.tesseract_cmd = str(TESSERACT)

app = FastAPI(title="BPIS API", version="0.2.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"], allow_methods=["GET", "POST"], allow_headers=["*"])


class Health(BaseModel):
    status: Literal["ok"]
    version: str
    ocr_available: bool
    ocr_languages: list[str]


class Medicine(BaseModel):
    medicine: str | None; category: str | None; match_type: Literal["exact", "alternative", "fuzzy", "unmatched"]
    confidence: float = Field(ge=0, le=100); verification_required: bool; source_text: str
    strength: str | None; morning: str | None; afternoon: str | None; night: str | None; duration: str | None; bengali_explanation: str


class Analysis(BaseModel):
    original_ocr_text: str; normalized_text: str; medicines: list[Medicine]; warnings: list[str]; processed_image_data_url: str


class VerifyMedicine(BaseModel):
    medicine: str | None = None; strength: str | None = None; morning: str | None = None; afternoon: str | None = None; night: str | None = None; duration: str | None = None


class VerifyRequest(BaseModel):
    original_ocr_text: str
    medicines: list[VerifyMedicine]


def languages() -> list[str]:
    try:
        return pytesseract.get_languages(config="")
    except (pytesseract.TesseractNotFoundError, OSError):
        return []


@app.get("/api/health", response_model=Health)
def health() -> Health:
    available = languages()
    return Health(status="ok", version="0.2.0", ocr_available=bool(available), ocr_languages=available)


@app.post("/api/analyze", response_model=Analysis)
async def analyze(file: Annotated[UploadFile, File(description="A JPG or PNG prescription image")]) -> Analysis:
    if file.content_type not in {"image/jpeg", "image/png"}:
        raise HTTPException(415, "Upload a JPG or PNG prescription image.")
    content = await file.read()
    if not content:
        raise HTTPException(400, "The uploaded file is empty.")
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(413, "The image exceeds the 10 MB upload limit.")
    try:
        image = Image.open(io.BytesIO(content)).convert("RGB")
    except (UnidentifiedImageError, OSError):
        raise HTTPException(400, "The uploaded file is not a valid image.") from None
    if not languages():
        raise HTTPException(503, "Tesseract OCR is unavailable. Install Tesseract OCR and restart the backend.")
    try:
        processed = preprocess_image(np.asarray(image))
        text = pytesseract.image_to_string(processed, lang=os.getenv("BPIS_OCR_LANGUAGE", "eng"))
    except pytesseract.TesseractError as error:
        raise HTTPException(422, "OCR could not process this image.") from error
    output = io.BytesIO(); Image.fromarray(processed).save(output, "PNG")
    result = process_ocr_text(text, str(DATASET))
    return Analysis(processed_image_data_url="data:image/png;base64," + base64.b64encode(output.getvalue()).decode(), **result)


@app.post("/api/verify")
def verify(data: VerifyRequest):
    return {"original_ocr_text": data.original_ocr_text, "verified_medicines": data.medicines, "notice": "Manual values are displayed for review only; the original OCR text remains unchanged."}
