# AI Resume Analyzer

A Streamlit app that extracts text from PDF resumes, detects contact info and skills, and computes a simple resume score using spaCy entity parsing.

## 🧩 Project Structure

- `app.py` - Streamlit user interface and flow
- `backend/processor.py` - PDF text extraction, contact regex, NLP processing
- `data/skills.json` - Skills dictionary used for matching
- `requirements.txt` - Python dependencies

## 🚀 Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate
```

2. Install requirements:

```bash
pip install -r requirements.txt
```

3. If you hit a `fitz` error, run:

```bash
pip install --upgrade pip
pip uninstall fitz -y
pip install PyMuPDF
```

> `fitz` is provided by `PyMuPDF`; installing the legacy `fitz` package may break imports.

4. (Optional) Confirm spaCy model:

```bash
python -m spacy validate
python -m spacy download en_core_web_sm
```

## ▶️ Run

```bash
streamlit run app.py
```

Open the URL seen in the console (usually `http://localhost:8501`).

## 🐞 Fitz issue fix in code

In `backend/processor.py`, import is now wrapped in a `try/except` that raises:
- "PyMuPDF is required for PDF parsing"
- installation guidance: `pip install PyMuPDF` (not `fitz`)

## 🔍 Behavior

1. Upload a PDF resume
2. `extract_text_from_pdf` (PyMuPDF) reads text
3. `extract_contact_info` searches for email/phone via regex
4. `analyze_resume` matches skills and extracts named entities
5. UI shows contact info, score, skills, and detected persons/orgs

## 🛠 Troubleshooting

- If PDF text extraction fails on certain files, ensure the PDF is not scanned/image-only. OCR is not included.
- If performance is slow on first run, spaCy model loading may take time.

## 📦 Dependencies

- streamlit
- PyMuPDF
- spacy
- en-core-web-sm
