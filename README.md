# BPIS — Bengali Prescription Intelligence System

BPIS is an academic prototype that makes information from clear printed prescriptions easier to inspect for Bengali-speaking, low-literacy populations. It does **not** diagnose, prescribe, change doses, or replace a doctor or registered pharmacist.

## Live demo

The public frontend is available at [bpis-v01.vercel.app](https://bpis-v01.vercel.app).

> The current Vercel deployment serves the frontend. Image analysis requires the OCR API, which must be hosted separately because its Tesseract dependency is not provided by Vercel's serverless runtime.

## BPIS v0.2

- Premium React + TypeScript + Vite frontend with a responsive OCR workspace and lazy-loaded React Three Fiber medical capsule hero.
- FastAPI backend that accepts real JPG/PNG uploads and runs OpenCV preprocessing, Tesseract OCR, medicine matching, structured extraction, and Bengali explanation generation.
- Multi-medicine grouping, confidence-aware exact/fuzzy matching, unmatched reporting, original OCR source visibility, and manual-verification response support.
- Missing values are shown as **Not detected**; BPIS does not guess clinical information.

```text
React workspace → FastAPI → OpenCV preprocessing → Tesseract OCR
               → segmentation + CSV matching → Bengali explanation + verification warnings
```

## Run locally

Install Python 3.10/3.11, Node.js 20+, and Tesseract OCR for Windows. The default Tesseract location supported is `C:\Program Files\Tesseract-OCR\tesseract.exe`.

```powershell
# Backend — from repository root
.\venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
python -m uvicorn backend.main:app --reload --port 8000
```

```powershell
# Frontend — second terminal
cd frontend
npm install
npm run dev
```

Open `http://127.0.0.1:5173`; the Vite development server proxies the API to port 8000. Use `http://127.0.0.1:8000/docs` for API documentation.

The original Streamlit v0.1 prototype remains available:

```powershell
.\venv\Scripts\python.exe -m streamlit run app.py
```

## Testing

```powershell
.\venv\Scripts\python.exe -m pytest tests\backend -q
cd frontend
npm run test -- --run
npm run build
```

## Sample prescription

`data/sample_prescriptions/test_01.png` is the v0.1 synthetic sample. Generate a multiple-medicine Review-III demonstration image with:

```powershell
.\venv\Scripts\python.exe scripts\generate_review3_demo.py
```

The generated sample contains Paracetamol 500 mg (`1-0-1`, 5 days) and Cetirizine 10 mg (`0-0-1`, 3 days). It contains no real patient data.

## Limitations

The dataset is a small academic CSV—not a clinical reference. OCR quality falls with handwriting, poor lighting, skew, or unusual layouts. CNN, RNN/LSTM, advanced ML, and Bengali voice output are future work. See [REVIEW3.md](REVIEW3.md) for Review-III scope.
