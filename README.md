# RAG QA Chatbot

A Retrieval-Augmented Generation (RAG) application that answers questions based on provided documents.

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Groq API Key ([get one here](https://console.groq.com))
- HuggingFace Token ([get one here](https://huggingface.co/settings/tokens))

### Setup

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd rag-qa-chatbot

# 2. Configure environment variables
cp .env.example .env
# Edit .env and add your API keys:
# - GROQ_API_KEY
# - HF_API_TOKEN

# 3. Add your documents
# Place PDF/TXT/MD files in: backend/data/documents/

# 4. Build Docker images
./docker.sh build

# 5. Start services
./docker.sh up

# 6. Run document ingestion
./docker.sh ingest
```

### Access

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 📁 Structure

```
rag-qa-chatbot/
├── backend/              # API + RAG Pipeline
│   ├── app/
│   │   ├── api/         # Routes API
│   │   ├── rag/         # Logique RAG
│   │   └── models/      # Schémas
│   ├── data/documents/  # Vos PDFs ici
│   └── requirements.txt
│
├── frontend/             # Interface Web
│   ├── app/
│   │   ├── components/  # Composants
│   │   └── services/    # API client
│   └── package.json
│
└── docker-compose.yml    # Configuration
```

---

## 🔧 Docker Commands

```bash
# Build Docker images
./docker.sh build

# Start all services
./docker.sh up

# Run document ingestion
./docker.sh ingest

# View logs
./docker.sh logs
./docker.sh backend-logs    # Backend only
./docker.sh frontend-logs   # Frontend only

# Stop services
./docker.sh down

# Restart services
./docker.sh restart

# Clean up (removes volumes)
./docker.sh clean
```

---

## 📚 Adding Documents

1. Place your PDF/TXT/MD files in `backend/data/documents/`
2. Run ingestion: `./docker.sh ingest`
3. Documents are now indexed and ready for queries

---

## 🤖 API Usage

### POST /api/ask

**Request:**
```bash
curl -X POST http://localhost:8000/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Your question here"}'
```

**Response:**
```json
{
  "answer": "Generated answer based on documents...",
  "sources": ["document1.pdf", "document2.pdf"],
  "contexts": [
    {
      "source": "/app/data/documents/document1.pdf",
      "page": 5,
      "content": "Relevant excerpt from the document..."
    }
  ]
}
```

---

## ⚙️ Configuration

Create a `.env` file with your API keys (see `.env.example` for template):

```env
# Groq API (for LLM generation)
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile

# HuggingFace (for embeddings)
HF_API_TOKEN=your_huggingface_token
HF_EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Vector Database
VECTOR_BACKEND=chroma
CHROMA_PERSIST_DIR=/app/vector_db

# Misc
TRANSFORMERS_NO_TF=1
```

---

## 🛠 Tech Stack

**Backend**: FastAPI, LangChain, Groq API, Chroma Vector DB  
**Frontend**: Next.js 14, React, TypeScript, Tailwind CSS  
**Infrastructure**: Docker, Docker Compose

---



---
