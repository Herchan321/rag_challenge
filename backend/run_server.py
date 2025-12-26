#!/usr/bin/env python
"""Run the FastAPI development server."""
import os
import sys
from pathlib import Path

import uvicorn

if __name__ == "__main__":
    # Set working directory to backend folder
    backend_dir = Path(__file__).parent
    os.chdir(backend_dir)
    sys.path.insert(0, str(backend_dir))

    # Start uvicorn server
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info",
    )
