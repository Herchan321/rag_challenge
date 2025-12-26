"""Simple ingestion CLI script"""
import logging
# Ensure backend folder is on sys.path so `import app.*` works even when executing
# this script directly (sys.path[0] may be the scripts/ folder).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# Try several import styles so the script works when executed as:
# - python scripts/ingest.py  (cwd=backend)
# - python -m backend.scripts.ingest (from repo root)
try:
    from app.rag.ingest import ingest_documents
except Exception:
    try:
        from backend.app.rag.ingest import ingest_documents
    except Exception:
        # Last resort: load module directly from file path so the script runs from any cwd
        import importlib.util

        _path = Path(__file__).resolve().parents[1] / "app" / "rag" / "ingest.py"
        spec = importlib.util.spec_from_file_location("ingest_module", str(_path))
        ingest_mod = importlib.util.module_from_spec(spec)
        sys.modules["ingest_module"] = ingest_mod
        spec.loader.exec_module(ingest_mod)
        ingest_documents = ingest_mod.ingest_documents

logging.basicConfig(level=logging.INFO)

if __name__ == "__main__":
    print("Starting ingestion...")
    # Use absolute path or relative to backend
    docs_path = Path(__file__).resolve().parents[1] / "data" / "documents"
    vectordb = ingest_documents(str(docs_path))
    if vectordb:
        print("Ingestion completed")
    else:
        print("Ingestion found no documents or failed")
