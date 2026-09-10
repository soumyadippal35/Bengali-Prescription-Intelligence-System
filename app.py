from pathlib import Path

import numpy as np
import pytesseract
import streamlit as st
from PIL import Image

from utils.bengali_generator import generate_bengali_output
from utils.image_processing import preprocess_image
from utils.medicine_matcher import find_medicine_in_text, load_medicine_dataset
from utils.prescription_parser import parse_prescription


st.set_page_config(
    page_title="BPIS - Bengali Prescription Intelligence System",
    page_icon="💊",
    layout="wide",
)

# Allow OCR to work immediately after the normal Windows installer, even if
# this terminal was open before Tesseract was added to PATH.
TESSERACT_PATH = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
if TESSERACT_PATH.exists():
    pytesseract.pytesseract.tesseract_cmd = str(TESSERACT_PATH)

try:
    medicine_list = load_medicine_dataset("data/medicine_dataset.csv")
except Exception as error:
    medicine_list = []
    st.error("Medicine dataset could not be loaded.")
    st.code(str(error))

st.title("💊 Bengali Prescription Intelligence System")
st.subheader("BPIS v0.1 - Prescription Understanding Prototype")
st.write(
    "BPIS is an academic prototype designed to process a prescription image, "
    "extract basic information using OCR, identify medicine names, and present "
    "the detected information in simple Bengali."
)
st.warning(
    "⚠️ Academic Prototype Only\n\nBPIS does not prescribe medicines, change "
    "dosages, or provide medical advice. Verify extracted information with a "
    "doctor or registered pharmacist."
)
st.divider()

with st.sidebar:
    st.header("🔬 BPIS v0.1")
    st.write("### Processing Pipeline")
    for step in (
        "1️⃣ Prescription Image Upload", "2️⃣ Image Preprocessing", "3️⃣ OCR",
        "4️⃣ Medicine Matching", "5️⃣ Dosage Extraction", "6️⃣ Duration Extraction",
        "7️⃣ Bengali Output",
    ):
        st.write(step)
    st.divider()
    st.write("### 📊 Dataset")
    st.write(f"Medicines available: **{len(medicine_list)}**")
    st.divider()
    st.write("### 🚀 Future Development")
    for item in ("Machine Learning", "Neural Networks", "CNN", "RNN / LSTM",
                 "Multiple Medicine Detection", "Bengali Voice Output", "Full Web Application"):
        st.write(f"⬜ {item}")

st.header("1️⃣ Upload Prescription")
uploaded_file = st.file_uploader("Select a prescription image", type=["jpg", "jpeg", "png"])

if uploaded_file is None:
    st.info("👆 Upload a prescription image to start BPIS. For the Review 2 demonstration, use a clear printed prescription.")
    st.divider()
    st.header("🏗️ BPIS v0.1 Architecture")
    st.code("""Prescription Image
        |
        v
Image Preprocessing → Tesseract OCR → Extracted Text
        |                         |
Medicine Matching           Rule-Based Parsing
        \_________________________/
                    |
                    v
Structured Information → Bengali Patient-Friendly Output""", language="text")
    st.divider()
    st.header("🎯 Review 2 Objective")
    st.write("The current prototype demonstrates the BPIS software pipeline. CNN, RNN/LSTM and ML models are future work.")
else:
    image = Image.open(uploaded_file).convert("RGB")
    st.header("2️⃣ Image Preprocessing")
    try:
        processed_image = preprocess_image(np.array(image))
    except Exception as error:
        st.error("Image preprocessing failed.")
        st.code(str(error))
        st.stop()

    original_column, processed_column = st.columns(2)
    with original_column:
        st.subheader("Original Prescription")
        st.image(image, use_container_width=True)
    with processed_column:
        st.subheader("Preprocessed Image")
        st.image(processed_image, use_container_width=True)
    st.success("Image preprocessing completed.")

    st.header("3️⃣ Prescription Analysis")
    if st.button("🔍 Analyze Prescription", type="primary"):
        st.header("4️⃣ OCR - Text Extraction")
        with st.spinner("Reading prescription..."):
            try:
                extracted_text = pytesseract.image_to_string(processed_image, lang="eng")
            except Exception as error:
                st.error("❌ OCR could not start. Make sure Tesseract OCR is installed correctly.")
                st.code(str(error))
                st.stop()

        if not extracted_text.strip():
            st.warning("⚠️ No readable text was detected. Use a clear, high-resolution printed prescription.")
            st.stop()

        st.success("OCR completed successfully.")
        st.text_area("Extracted Prescription Text", extracted_text, height=200)
        st.header("5️⃣ Medicine Name Detection")
        medicine, confidence = find_medicine_in_text(extracted_text, medicine_list)
        prescription_data = parse_prescription(extracted_text, medicine, confidence)

        st.header("6️⃣ Extracted Prescription Information")
        medicine_column, strength_column, dosage_column, duration_column = st.columns(4)
        medicine_column.metric("💊 Medicine", prescription_data["medicine"] or "Not Detected")
        strength_column.metric("⚖️ Strength", prescription_data["strength"] or "Not Detected")
        dosage = prescription_data["dosage"]
        dosage_column.metric("⏰ Dosage", "-".join(dosage.values()) if dosage else "Not Detected")
        duration = prescription_data["duration"]
        duration_column.metric("📅 Duration", f"{duration} days" if duration else "Not Detected")

        st.subheader("🔎 Medicine Matching Result")
        if medicine and confidence >= 90:
            st.success(f"Medicine detected: **{medicine}**\n\nMatching confidence: **{confidence}%**")
        elif medicine:
            st.warning(f"Possible medicine detected: **{medicine}**\n\nMatching confidence: **{confidence}%**. Please verify manually.")
        else:
            st.warning("Medicine could not be confidently identified from the current medicine dataset.")

        st.header("7️⃣ Bengali Patient-Friendly Output")
        st.markdown(generate_bengali_output(prescription_data))
        st.header("8️⃣ BPIS Processing Status")
        image_status, ocr_status, medicine_status, output_status = st.columns(4)
        image_status.success("Image ✓")
        ocr_status.success("OCR ✓")
        if medicine:
            medicine_status.success("Medicine ✓")
        else:
            medicine_status.warning("Medicine ?")
        output_status.success("Bengali Output ✓")
        st.divider()
        st.warning("⚠️ Important: OCR or medicine matching may contain errors. BPIS must not be used to independently decide, change, start, or stop medication. Always verify with a doctor or registered pharmacist.")
