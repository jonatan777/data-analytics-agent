# app/main.py

import logging
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, UploadFile
from pydantic import BaseModel

from agents.crew import run_crew
from services.vector_store import save_document
from services.full_analysis import run_full_analysis

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


ALLOWED_EXTENSIONS = {".csv"}


class TextRequest(BaseModel):
    text: str


class QuestionRequest(BaseModel):
    question: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs("data", exist_ok=True)
    os.makedirs("charts", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)
    logger.info("Application started")
    yield
    logger.info("Application shutting down")


app = FastAPI(
    title="Multi-Agent SaaS",
    description="RAG + Data Analytics with CrewAI agents",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/upload")
def upload(body: TextRequest):
    if not body.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    try:
        save_document(body.text)
        return {"message": "Documento salvo com sucesso"}
    except Exception as exc:
        logger.exception("Failed to save document")
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/ask")
def ask(body: QuestionRequest):
    if not body.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    try:
        result = run_crew(body.question)
        return {"response": str(result)}
    except Exception as exc:
        logger.exception("Failed to process question")
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/upload-csv")
async def upload_csv(file: UploadFile):
    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type '{ext}'. Allowed: {ALLOWED_EXTENSIONS}",
        )

    os.makedirs("data", exist_ok=True)
    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)

    try:
        pdf_path = run_full_analysis(file_path)
        return {"message": "Análise concluída", "report": pdf_path}
    except Exception as exc:
        logger.exception("Failed to analyze CSV")
        raise HTTPException(status_code=500, detail=str(exc))
