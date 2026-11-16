from typing import Any

from backend.utils.prescription_segmenter import segment_prescription
from backend.utils.text_normalizer import normalize_ocr_text
from utils.bengali_generator import generate_bengali_explanation
from utils.medicine_matcher import find_medicine_match, load_medicine_records
from utils.prescription_parser import extract_structured_fields


def process_ocr_text(original_ocr_text: str, dataset_path: str) -> dict[str, Any]:
    normalized_text = normalize_ocr_text(original_ocr_text)
    records, medicines = load_medicine_records(dataset_path), []
    for segment in segment_prescription(normalized_text, records):
        match = find_medicine_match(segment["candidate_line"] or segment["source_text"], records)
        fields = extract_structured_fields(segment["source_text"])
        entry = {"medicine": match["medicine"], "category": match["category"], "match_type": match["match_type"], "confidence": match["confidence"], "source_text": segment["source_text"], **fields}
        entry["verification_required"] = entry["medicine"] is None or entry["confidence"] < 90 or any(value is None for value in fields.values())
        entry["bengali_explanation"] = generate_bengali_explanation(entry)
        medicines.append(entry)
    warnings = ["BPIS is an academic OCR prototype. Verify every result with a doctor or registered pharmacist."]
    if not normalized_text:
        warnings.append("No readable text was detected. Use a clear, high-resolution printed prescription.")
    if any(item["medicine"] is None for item in medicines):
        warnings.append("At least one entry could not be matched to the local medicine dataset.")
    if any(item["verification_required"] for item in medicines):
        warnings.append("One or more fields need manual verification; missing values were not guessed.")
    return {"original_ocr_text": original_ocr_text, "normalized_text": normalized_text, "medicines": medicines, "warnings": warnings}
