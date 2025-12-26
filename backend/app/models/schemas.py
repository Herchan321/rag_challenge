"""Pydantic schemas for API requests and responses."""
from typing import List, Optional

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    """Request model for /ask endpoint."""

    question: str = Field(..., description="The question to answer")

    class Config:
        """Pydantic configuration."""

        json_schema_extra = {"example": {"question": "What is RAG?"}}


class ContextDocument(BaseModel):
    """A retrieved context document."""

    source: Optional[str] = Field(None, description="Source document identifier")
    page: Optional[int] = Field(None, description="Page number in source")
    content: str = Field(..., description="Document content")


class AnswerResponse(BaseModel):
    """Response model for /ask endpoint."""

    answer: str = Field(..., description="Generated answer")
    contexts: List[ContextDocument] = Field(
        default_factory=list, description="Retrieved contexts"
    )
