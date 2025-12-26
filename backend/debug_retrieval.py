
import sys
import os
from pathlib import Path

# Add backend to sys.path
sys.path.insert(0, str(Path(__file__).parent))

from app.rag.retriever import retrieve
from app.config import settings

def test():
    print(f"Testing retrieval with DB at: {settings.CHROMA_PERSIST_DIR}")
    query = "What is the treasure?"
    print(f"Query: {query}")
    
    try:
        docs = retrieve(query, k=3)
        print(f"Found {len(docs)} documents.")
        for i, doc in enumerate(docs):
            print(f"--- Doc {i+1} ---")
            print(f"Source: {doc.metadata.get('source', 'unknown')}")
            print(f"Content: {doc.page_content[:100]}...")
    except Exception as e:
        print(f"Error during retrieval: {e}")

if __name__ == "__main__":
    test()
