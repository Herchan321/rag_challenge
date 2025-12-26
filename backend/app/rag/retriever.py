"""Vector search / retriever using Hugging Face embeddings + Chroma + Re-ranking"""

from typing import List
import logging

from langchain_community.embeddings import HuggingFaceEmbeddings
from sentence_transformers import CrossEncoder

from ..config import settings
from ..db.vector_store import VectorStore

logger = logging.getLogger(__name__)

# Global instance for re-ranker to avoid reloading
_reranker = None

def get_reranker():
    global _reranker
    if _reranker is None:
        model_name = "amberoad/bert-multilingual-passage-reranking-msmarco"
        logger.info("Loading re-ranker model: %s", model_name)
        _reranker = CrossEncoder(model_name)
    return _reranker

def retrieve(query: str, k: int = 5):
    """Return top-k matching documents for `query` using vector search + re-ranking.
    """
    model_name = settings.HF_EMBEDDING_MODEL
    embedder = HuggingFaceEmbeddings(model_name=model_name)

    # Build vector store
    vs = VectorStore(persist_directory=settings.CHROMA_PERSIST_DIR, embedding_function=embedder)

    # 1. Retrieve candidates
    initial_k = k
    try:
        query_vector = embedder.embed_query(query)
        docs = vs.query_by_vector(query_vector, top_k=initial_k)
    except Exception as e:
        logger.warning("Vector search failed: %s", e)
        return []

    if not docs:
        return []

    # 2. Re-rank using CrossEncoder
    # Disabled for multilingual support as most re-rankers are English-centric
    # and working multilingual ones are large or hard to configure.
    # The multilingual embedding model should be sufficient.
    return docs[:k]

    # try:
    #     reranker = get_reranker()
    #     # Prepare pairs [query, doc_content]
    #     pairs = [[query, d.page_content] for d in docs]
    #     scores = reranker.predict(pairs)

    #     # Attach scores and sort
    #     scored_docs = list(zip(docs, scores))
    #     scored_docs.sort(key=lambda x: x[1], reverse=True)

    #     # Select top k
    #     top_docs = [d for d, s in scored_docs[:k]]
    #     logger.info("Re-ranking complete. Top score: %f", scored_docs[0][1])
    #     return top_docs

    # except Exception as e:
    #     logger.error("Re-ranking failed: %s. Returning vector results.", e)
    #     return docs[:k]
