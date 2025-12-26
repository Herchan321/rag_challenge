"""LLM call / response generation using Groq"""

import logging
import os
from typing import List, Optional, Any

import requests

from ..config import settings

logger = logging.getLogger(__name__)


def _build_prompt(question: str, contexts: List[str]) -> str:
    """Build the prompt for the LLM using the question and retrieved contexts."""
    ctx_text = "\n\n---\n\n".join(contexts)
    return (
        "Answer the question based on the context below. "
        "If the context contains relevant information, use it to answer. "
        "Be concise and direct.\n\n"
        f"Context:\n{ctx_text}\n\n"
        f"Question: {question}\n\n"
        f"Answer:"
    )


def generate_answer(query: str, contexts: List[Any]) -> str:
    """Generate an answer using Groq AI."""
    contexts_texts = [
        c.page_content if hasattr(c, "page_content") else str(c)
        for c in (contexts or [])
    ]

    prompt = _build_prompt(query, contexts_texts[:10])

    if settings.GROQ_API_KEY:
        try:
            logger.info("Attempting Groq generation with model: %s", settings.GROQ_MODEL)
            return generate_with_groq(
                prompt, 
                model=settings.GROQ_MODEL, 
                api_key=settings.GROQ_API_KEY
            )
        except Exception as e:
            logger.error("Groq generation failed: %s", e, exc_info=True)

    logger.info("Returning fallback answer")
    if contexts_texts:
        snippets = "\n\n---\n\n".join(contexts_texts[:5])
        return (
            "Désolé, je n'ai pas pu générer une réponse via un LLM configuré. "
            "Voici les extraits pertinents extraits des documents indexés :\n\n" + snippets
        )
    
    return "Désolé, je n'ai pas pu générer une réponse et aucun contexte pertinent n'a été retrouvé."


def generate_with_groq(
    prompt: str, 
    model: Optional[str] = None, 
    max_tokens: int = 512, 
    api_key: Optional[str] = None
) -> str:
    """Call Groq API to generate an answer."""
    api_key = api_key or os.getenv("GROQ_API_KEY")
    model = model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    
    if not api_key:
        raise ValueError("GROQ_API_KEY not set")
    
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": 0.0,
    }
    
    try:
        logger.info("Calling Groq API with model %s (timeout=45s)", model)
        resp = requests.post(url, json=payload, headers=headers, timeout=45)
        resp.raise_for_status()
        data = resp.json()
        
        if "choices" in data and data["choices"]:
            answer = data["choices"][0]["message"]["content"].strip()
            logger.info("Groq generation succeeded")
            return answer
        
        logger.error("Unexpected Groq response format: %s", data)
        raise ValueError(f"Could not parse Groq response: {data}")
    except requests.exceptions.Timeout:
        logger.error("Groq API timeout after 45 seconds")
        raise
    except requests.exceptions.RequestException as e:
        logger.error("Groq API request failed: %s", e)
        raise
