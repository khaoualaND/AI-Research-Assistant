
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.generation.rag_pipeline import answer_question


app = FastAPI(
    title="Atlas HR Assistant API",
    description="A local RAG-based company HR assistant",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Atlas HR Assistant API is running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    result = answer_question(request.question)

    return result
