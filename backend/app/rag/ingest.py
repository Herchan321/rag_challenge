"""Parsing, chunking, embeddings (Hugging Face)"""

import os
import logging
from typing import Optional

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    DirectoryLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.vectorstores import Chroma

from ..config import settings

logger = logging.getLogger(__name__)


def ingest_documents(path: str, persist_directory: Optional[str] = None):
    """Parse documents from `path`, split into chunks, compute embeddings and store them in Chroma.

    Uses Hugging Face embeddings (SentenceTransformers by default).
    """

    if not persist_directory:
        persist_directory = settings.CHROMA_PERSIST_DIR

    # Set HF token if provided
    if settings.HF_API_TOKEN:
        os.environ.setdefault("HUGGINGFACEHUB_API_TOKEN", settings.HF_API_TOKEN)

    # Load documents (PDF, TXT, MD)
    loaders = [
        DirectoryLoader(path, glob="**/*.pdf", loader_cls=PyPDFLoader),
        DirectoryLoader(path, glob="**/*.txt", loader_cls=TextLoader),
        DirectoryLoader(path, glob="**/*.md", loader_cls=TextLoader),
    ]

    documents = []
    for loader in loaders:
        try:
            docs = loader.load()
            documents.extend(docs)
            logger.info("Loaded %d docs from loader %s", len(docs), loader)
        except Exception as e:
            logger.warning("Loader %s failed: %s", loader, e)

    if not documents:
        logger.warning("No documents found in %s", path)
        return None

    # Chunking
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(documents)

    logger.info("Split into %d chunks", len(chunks))

    # Embeddings (Hugging Face)
    model_name = settings.HF_EMBEDDING_MODEL
    embeddings = HuggingFaceEmbeddings(model_name=model_name)

    # Vector store (Chroma)
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_directory,
    )

    vectordb.persist()

    logger.info("✅ Ingestion finished: %d chunks indexed into %s", len(chunks), persist_directory)

    return vectordb
