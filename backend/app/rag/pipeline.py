"""RAG pipeline orchestration"""
import logging
from .ingest import ingest_documents
from .retriever import retrieve
from .generator import generate_answer

logger = logging.getLogger(__name__)

class RAGPipeline:
    def __init__(self, store=None):
        self.store = store

    def answer(self, question: str, k: int = 10):
        """Retrieve contexts and generate an answer.

        The returned `contexts` are serialized to simple dicts so the response is JSON serializable.
        """
        contexts = retrieve(question, k=k)
        
        # Log retrieved contexts for debugging
        logger.info(f"Retrieved {len(contexts)} contexts for query: '{question}'")
        for i, ctx in enumerate(contexts):
            content_preview = ctx.page_content[:200].replace('\n', ' ') if hasattr(ctx, 'page_content') else str(ctx)[:200]
            source = ctx.metadata.get('source', 'unknown') if hasattr(ctx, 'metadata') else 'unknown'
            logger.info(f"Context {i+1} [{source}]: {content_preview}...")

        answer = generate_answer(question, contexts)

        serialized = []
        sources = set()
        for c in contexts or []:
            # LangChain Document
            if hasattr(c, "page_content"):
                source_file = c.metadata.get("source") if c.metadata else None
                if source_file:
                    # Extract just filename from path
                    import os
                    sources.add(os.path.basename(source_file))
                serialized.append(
                    {
                        "source": source_file,
                        "page": c.metadata.get("page") if c.metadata else None,
                        "content": c.page_content,
                    }
                )
            else:
                serialized.append({"source": None, "page": None, "content": str(c)})

        return {"answer": answer, "sources": list(sources), "contexts": serialized}
