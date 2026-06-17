from fastapi import FastAPI, UploadFile, File
import os
from backend.rag import RAG

app = FastAPI()
rag = RAG()

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# ---------- UPLOAD PDF ----------
@app.post("/upload")
async def upload(file: UploadFile = File(...)):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    rag.process_pdf(file_path)

    return {"message": "PDF processed successfully"}


# ---------- ASK QUESTION ----------
@app.get("/ask")
def ask(query: str):

    results = rag.search(query)

    context = " ".join(results)
    context = context.replace("\n", " ")

    return {
    "query": query,
    "answer": f"Based on context: {context}",
    "context": context
    }