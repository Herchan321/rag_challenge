"""Chroma-backed VectorStore wrapper"""

import logging
from typing import Optional, List

from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

from ..config import settings

logger = logging.getLogger(__name__)


class VectorStore:
    def __init__(self, persist_directory: Optional[str] = None, embedding_function=None):
        if not persist_directory:
            persist_directory = settings.CHROMA_PERSIST_DIR

        self.persist_directory = persist_directory
        self.embedding_function = embedding_function
        self._db: Optional[Chroma] = None

        # Try to load existing DB if present
        self._init_db()

    def _init_db(self):
        try:
            self._db = Chroma(persist_directory=self.persist_directory, embedding_function=self.embedding_function)
            logger.info("Chroma DB initialized at %s", self.persist_directory)
        except Exception as e:
            logger.warning("Failed to initialize Chroma from directory %s: %s", self.persist_directory, e)
            self._db = None

    def add_documents(self, documents: List[Document], ids: List[str] | None = None):
        if not self._db:
            raise RuntimeError("Vector DB not initialized")
        self._db.add_documents(documents, ids=ids)
        self._db.persist()

    def query_by_vector(self, vector, top_k: int = 5):
        if not self._db:
            logger.warning("query_by_vector called but vector DB not initialized")
            return []
        try:
            results = self._db.similarity_search_by_vector(vector, k=top_k)
            return results
        except Exception as e:
            logger.exception("Chroma similarity_search_by_vector failed: %s", e)
            return []

    def query(self, query_text: str, top_k: int = 5):
        if not self._db:
            logger.warning("query called but vector DB not initialized")
            return []
        try:
            return self._db.similarity_search(query_text, k=top_k)
        except Exception as e:
            logger.exception("Chroma similarity_search failed: %s", e)
            return []

    def persist(self):
        if self._db:
            self._db.persist()

    def is_initialized(self) -> bool:
        return self._db is not None
