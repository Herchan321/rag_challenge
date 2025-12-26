"""API routes for RAG QA chatbot."""
import logging
from typing import Any

from fastapi import APIRouter, HTTPException

from ..models.schemas import AskRequest
from ..rag.pipeline import RAGPipeline

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/ask")
def ask(request: AskRequest) -> dict[str, Any]:
    """Process a question and return RAG-based answer with contexts."""
    try:
        pipeline = RAGPipeline()
        response = pipeline.answer(request.question)
        return response
    except Exception as e:
        logger.exception("Error processing question: %s", request.question)
        raise HTTPException(status_code=500, detail="Failed to process question")
