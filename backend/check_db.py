
import sys
import os
from pathlib import Path

# Add backend to sys.path
sys.path.insert(0, str(Path(__file__).parent))

from app.config import settings
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def check_db():
    print(f"Checking DB at: {settings.CHROMA_PERSIST_DIR}")
    
    if not os.path.exists(settings.CHROMA_PERSIST_DIR):
        print("❌ DB directory does not exist!")
        return

    try:
        embeddings = HuggingFaceEmbeddings(model_name=settings.HF_EMBEDDING_MODEL)
        db = Chroma(persist_directory=settings.CHROMA_PERSIST_DIR, embedding_function=embeddings)
        
        # Get all documents (this might be slow if huge, but for a challenge it's fine)
        # Chroma doesn't have a simple "get all" without a query usually, but we can try getting collection stats
        print(f"Collection count: {db._collection.count()}")
        
        if db._collection.count() == 0:
            print("⚠️ The database is empty! Did you run './docker.sh ingest'?")
            return

        # Peek at one document
        results = db.similarity_search("the", k=1)
        if results:
            print("\n--- Sample Document ---")
            print(f"Source: {results[0].metadata.get('source')}")
            print(f"Content Preview: {results[0].page_content[:200]}...")
        else:
            print("Could not retrieve a sample document.")

    except Exception as e:
        print(f"Error accessing DB: {e}")

if __name__ == "__main__":
    check_db()
