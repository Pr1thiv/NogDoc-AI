# NogDoc-AI
# StudyDoc AI

AI study assistant that reads typed and handwritten notes, generates flashcards, 
and lets you chat with your own documents (OCR + RAG).

## Problem
Students juggle scattered PDFs, slides, past papers, and handwritten notes 
with no easy way to search or self-test on them.

## Architecture (planned)
Upload → OCR/extraction → structured content → flashcard generation + RAG index 
→ Gradio chat/quiz UI, with a "review due" flagging system.

## Tech stack
PyMuPDF, pdfplumber, Tesseract, EasyOCR, TrOCR, FAISS/Chroma, LlamaIndex, Gradio.

## Data
- Typed lecture material: MIT OpenCourseWare (CC-licensed)
- Past exam papers: [source link]
- Handwritten notes: HumynLabs Handwritten-Computer-Science-Notes-Dataset (Hugging Face)

## Status
In progress — Stage 0 of 6 (data collection and repo setup).
