# BPIS v0.1 — Review 2 Documentation

## Project statement

**BPIS** means **Bengali Prescription Intelligence System**. Its objective is to process prescription images, extract basic prescription information, and display detected information in a simpler Bengali form for patient-friendly understanding.

## Demonstrated system

The Review 2 prototype demonstrates this working flow:

1. Upload a synthetic, clear printed prescription image.
2. Preprocess it using OpenCV (grayscale, enlargement, denoising, thresholding).
3. Extract printed English text using Tesseract OCR.
4. Match a medicine name against the local medicine dataset.
5. Extract basic strength, dosage, and duration using transparent rules.
6. Generate a Bengali patient-friendly explanation.

## Demonstration input

The repository uses only a synthetic academic prescription:

```text
Patient: Demo Patient
Tab. Paracetamol 500 mg
1-0-1
5 days
```

No real patient information is included.

## Demonstration output

For the demo image, the application displays:

- Medicine: Paracetamol
- Strength: 500 mg
- Dosage: 1-0-1
- Duration: 5 days
- Bengali patient-friendly output
- Image/OCR/medicine/output processing status

## Review 2 implementation status

Implemented in v0.1:

- Streamlit image-upload interface
- OpenCV preprocessing
- Tesseract OCR
- Local medicine-name dataset and fuzzy matching
- Rule-based parsing for basic fields
- Bengali explanation generator

Not implemented in v0.1 (future work):

- CNN-based analysis
- RNN/LSTM-based sequence analysis
- Advanced machine-learning models
- Handwritten Bengali prescription recognition
- Multiple-medicine extraction
- Bengali voice output
- A full deployed web application

## Suggested viva answers

**What is BPIS?**
BPIS is an academic prototype that interprets information already written on a prescription and displays a simpler Bengali explanation. It does not provide medical advice.

**Why no CNN yet?**
v0.1 first establishes a complete, testable OCR and rule-based pipeline. CNN-based work requires an appropriately labelled prescription-image dataset and is planned for later evaluation.

**Why consider RNN/LSTM later?**
Prescription text is sequential, so sequence models could be researched later for information extraction after a suitable annotated dataset is prepared.

**Is it safe to use independently for medication decisions?**
No. OCR and matching can make errors. Users must verify information with a doctor or registered pharmacist.

## Evidence

The README includes five screenshots from the working application using the synthetic demonstration image.
