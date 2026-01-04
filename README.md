# AI-Powered Form Filling Assistant for Indian Citizen Services

## Problem Statement
Citizens often need to fill multiple government forms using documents such as Aadhaar and PAN.
This project automatically extracts information from uploaded documents and auto-fills
government form fields, reducing errors and manual effort.

## Features
- Upload Aadhaar / PAN (Image or PDF)
- OCR-based text extraction
- Named Entity Recognition (NER)
- Auto-fill government form fields
- Editable dummy form
- Download filled form as PDF

## Tech Stack
- Backend: FastAPI
- Frontend: Streamlit
- OCR: PaddleOCR
- NLP: HuggingFace Transformers
- PDF Generation: ReportLab

## Architecture
Document Upload → OCR → Entity Extraction → Form Mapping → Auto-Fill → PDF Output

## How to Run
### Backend
```bash
cd backend/app
pip install -r requirements.txt
python -m uvicorn main:app --reload
