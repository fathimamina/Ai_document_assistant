# AI Document Assistant

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDFs and ask questions about their contents.

## Features

- PDF Upload
- Text Chunking
- Sentence Transformer Embeddings
- FAISS Vector Search
- FastAPI Backend
- Streamlit Frontend

## Tech Stack

- Python
- FastAPI
- Streamlit
- FAISS
- Sentence Transformers
- PyMuPDF

## Run

```bash
uvicorn backend.main:app --reload
```

```bash
streamlit run frontend/app.py
```
