# Bengali Prescription Intelligence System (BPIS)

## BPIS v0.1 — Prescription Understanding Prototype

BPIS is an academic prototype that processes a prescription image, extracts basic prescription information, and presents the detected information in simple Bengali for patient-friendly understanding.

> **Medical disclaimer:** BPIS is not a medical device and does not diagnose, prescribe, change doses, or recommend medication. OCR and automatic extraction can be wrong. Always verify a prescription with a doctor or registered pharmacist.

## Project objective

The project explores how prescription information can be made easier to understand for Bengali-speaking and low-literacy users. Version 0.1 demonstrates a transparent, end-to-end software pipeline using OCR and rules rather than clinical decision-making.

## BPIS v0.1 workflow

```text
Prescription image
       ↓
OpenCV image preprocessing
       ↓
Tesseract OCR
       ↓
Extracted prescription text
       ↓
Medicine-name matching + rule-based parsing
       ↓
Structured information: medicine, strength, dosage, duration
       ↓
Bengali patient-friendly output
```

## Architecture

```text
User → Streamlit upload → OpenCV → Tesseract OCR → Extracted text
                                                  ├─ Medicine dataset + fuzzy matching
                                                  └─ Rule-based parser
                                                               ↓
                                                Bengali explanation generator → User
```

## Technologies used

- Python and Streamlit for the local interface
- OpenCV and NumPy for image preprocessing
- Tesseract OCR through PyTesseract for English printed-text extraction
- Pillow for image handling
- Pandas for the medicine-name dataset
- RapidFuzz for exact/fuzzy medicine matching

## Screenshots

All screenshots below are from the running BPIS application using the repository's synthetic academic prescription. No real patient information is shown.

### Home and prescription upload

![BPIS home and upload](screenshots/01-upload-and-home.png)

### Image preprocessing

![Original and preprocessed prescription](screenshots/02-image-preprocessing.png)

### OCR and extracted information

![OCR and extraction](screenshots/04-ocr-and-extraction.png)

### Bengali patient-friendly output

![Bengali output](screenshots/07-bengali-output.png)

### Processing status

![Processing status](screenshots/08-processing-status.png)

## Installation

1. Install Python 3.10 or 3.11 and Tesseract OCR. Confirm both commands work in a new terminal:

   ```powershell
   python --version
   tesseract --version
   ```

2. Clone the repository and enter it:

   ```powershell
   git clone https://github.com/YOUR-USERNAME/bengali-prescription-intelligence-system.git
   cd bengali-prescription-intelligence-system
   ```

3. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies and launch BPIS:

   ```powershell
   pip install -r requirements.txt
   streamlit run app.py
   ```

Open the local URL printed by Streamlit, normally `http://localhost:8501`.

## Project structure

```text
bengali-prescription-intelligence-system/
├── app.py
├── requirements.txt
├── README.md
├── REVIEW2.md
├── data/
│   ├── medicine_dataset.csv
│   └── sample_prescriptions/
│       └── test_01.png
├── screenshots/
│   ├── 01-upload-and-home.png
│   ├── 02-image-preprocessing.png
│   ├── 04-ocr-and-extraction.png
│   ├── 07-bengali-output.png
│   └── 08-processing-status.png
└── utils/
    ├── __init__.py
    ├── image_processing.py
    ├── medicine_matcher.py
    ├── prescription_parser.py
    └── bengali_generator.py
```

## Example demonstration

The included image `data/sample_prescriptions/test_01.png` is a synthetic academic demo with the following printed content:

```text
PRESCRIPTION
Patient: Demo Patient
Tab. Paracetamol 500 mg
1-0-1
5 days
```

For this image, the expected v0.1 output is:

| Field | Expected detected value |
| --- | --- |
| Medicine | Paracetamol |
| Strength | 500 mg |
| Dosage | 1-0-1 |
| Duration | 5 days |

## Current limitations

- Designed primarily for clear, printed English prescriptions.
- OCR performance can decline on handwriting, poor-quality images, and unusual layouts.
- The parser recognizes only basic strength, dosage, and duration patterns.
- v0.1 reports one best medicine match from a small local dataset.
- It does not provide clinical advice or independently alter prescription instructions.

## Future roadmap

| Version | Planned direction |
| --- | --- |
| v0.2 | Multiple-medicine extraction, parser improvements, larger dataset |
| v0.3 | Annotated data, ML baseline, evaluation metrics |
| v0.4 | CNN-based image/prescription analysis research |
| v0.5 | RNN/LSTM sequence-understanding research |
| v0.6 | Bengali voice output |
| v1.0 | More complete web application and Bengali language support |

CNN, RNN/LSTM, and advanced machine learning are **not implemented in BPIS v0.1**.

## Academic context and Review 2 status

BPIS is a final-year academic project. Review 2 demonstrates the complete v0.1 pipeline: upload, OpenCV preprocessing, Tesseract OCR, medicine-name matching, rule-based extraction, and Bengali output. See [REVIEW2.md](REVIEW2.md) for the review demonstration scope and talking points.

## License and responsible use

This repository is an educational prototype. Do not upload real patient prescriptions, credentials, API keys, or other sensitive data.
