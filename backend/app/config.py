"""Configuration / env variables"""
import os
from pathlib import Path
from typing import Optional

try:
    from pydantic_settings import BaseSettings
except Exception:
    from pydantic import BaseSettings

# Calculate absolute path to .env file
BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"

class Settings(BaseSettings):
    # Groq LLM provider
    GROQ_API_KEY: Optional[str] = None
    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    
    # Hugging Face (for embeddings only)
    HF_API_TOKEN: Optional[str] = None
    HF_EMBEDDING_MODEL: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    
    # Vector database
    VECTOR_BACKEND: str = "chroma"
    CHROMA_PERSIST_DIR: str = str(BASE_DIR / "backend" / "vector_db")

    class Config:
        env_file = str(ENV_FILE)
        case_sensitive = False
        extra = "ignore"  # Ignore extra env variables not defined in Settings

settings = Settings()
