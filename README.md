# 🤖 RAG QA Chatbot

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![TypeScript](https://img.shields.io/badge/typescript-5.0+-blue.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue.svg)

A professional, production-ready **Retrieval-Augmented Generation (RAG)** application designed to answer questions based on your custom documents. This project leverages the power of **Groq (Llama 3)** for generation and **HuggingFace** for multilingual embeddings, wrapped in a modern **FastAPI** backend and **Next.js** frontend.

---

## ✨ Key Features

- **🧠 Advanced RAG Pipeline**: Uses LangChain to retrieve relevant context and generate accurate answers.
- **🌍 Multilingual Support**: Optimized for **English** and **French** documents using the `paraphrase-multilingual-MiniLM-L12-v2` embedding model.
- **⚡ Ultra-Fast Inference**: Powered by **Groq** API (Llama 3 models) for near-instantaneous responses.
- **🔍 Vector Search**: Utilizes **ChromaDB** for efficient similarity search and context retrieval.
- **🐳 Fully Dockerized**: One-command setup for the entire stack (Frontend, Backend, Database).
- **🎨 Modern UI**: Clean, responsive chat interface built with **Next.js 14**, **TypeScript**, and **Tailwind CSS**.

---

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI
- **RAG/LLM**: LangChain, Groq API
- **Embeddings**: HuggingFace (`sentence-transformers`)
- **Vector DB**: ChromaDB
- **Processing**: PyPDF, TikToken

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **State**: React Hooks

---

## 🚀 Quick Start

### Prerequisites
- **Docker** and **Docker Compose** installed.
- **Groq API Key**: [Get one here](https://console.groq.com).
- **HuggingFace Token**: [Get one here](https://huggingface.co/settings/tokens).

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd rag-qa-chatbot
```

### 2. Configure Environment
Create a `.env` file in the root directory based on the example:
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
```ini
# LLM Provider (Groq)
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile

# Embeddings (HuggingFace)
HF_API_TOKEN=your_hf_token_here
HF_EMBEDDING_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2

# Vector Database
VECTOR_BACKEND=chroma
CHROMA_PERSIST_DIR=/app/vector_db
```

### 3. Add Documents
Place your PDF, TXT, or MD files in the documents folder:
```bash
# Copy your files to:
backend/data/documents/
```

### 4. Build & Run
Use the provided helper script to manage the application:

```bash
# Build and start services
./docker.sh up

# Run document ingestion (Index your files)
./docker.sh ingest
```

Your application is now running!
- **Frontend**: [http://localhost:3000](http://localhost:3000)
- **Backend API**: [http://localhost:8000](http://localhost:8000)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🔧 Management Commands

The `docker.sh` script simplifies common tasks:

| Command | Description |
|---------|-------------|
| `./docker.sh build` | Build Docker images |
| `./docker.sh up` | Start all services in background |
| `./docker.sh down` | Stop and remove containers |
| `./docker.sh ingest` | **Important**: Run this after adding new documents |
| `./docker.sh logs` | View logs for all services |
| `./docker.sh clean` | Remove containers and volumes (resets DB) |

---

## 📂 Project Structure

```
rag-qa-chatbot/
├── backend/                # Python FastAPI Backend
│   ├── app/
│   │   ├── api/            # API Routes
│   │   ├── db/             # Vector Database Logic
│   │   ├── models/         # Pydantic Models
│   │   └── rag/            # RAG Core (Ingest, Retrieve, Generate)
│   ├── data/documents/     # Document Storage
│   ├── scripts/            # Utility Scripts (Ingestion)
│   └── vector_db/          # ChromaDB Persistence
│
├── frontend/               # Next.js Frontend
│   ├── app/
│   │   ├── components/     # React Components (Chat Interface)
│   │   └── services/       # API Client
│   └── public/             # Static Assets
│
├── docker-compose.yml      # Docker Orchestration
└── docker.sh               # Management Script
```

---

## 🐛 Troubleshooting

**Issue: "Context not found" or poor answers in French?**
- Ensure you are using the multilingual embedding model in `.env`:
  `HF_EMBEDDING_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`
- Re-run ingestion: `./docker.sh ingest`

**Issue: Docker permission errors?**
- On Linux/Mac, you might need `sudo` or check file permissions for `docker.sh`.
- Ensure `chmod +x docker.sh` has been run.

---

## 📜 License

This project is licensed under the MIT License.
