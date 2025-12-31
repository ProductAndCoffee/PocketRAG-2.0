# PocketRAG 2.0 (Local LLM Edition)

A lightweight, local, folder-aware RAG application using **Ollama** and **Llama 3.1 8B**.

## Features
- ⚡ **Fully Local**: Uses Llama 3 via Ollama. No data leaves your machine.
- 📂 **Subject Organization**: Group PDFs into folders.
- 💬 **Context-Aware Chat**: specialized RAG.

## Prerequisites
1. [Download and Install Ollama](https://ollama.com/)
2. Pull the model:
   ```bash
   ollama pull llama3.1:8b
   ```

## Quick Start

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env from example
cp .env.example .env
# Edit .env if needed (defaults work for Ollama default)

uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Configuration

The system uses **Smart Defaults** for LLM selection:

1.  **Ollama (Default)**: If no configuration is provided, it automatically tries to connect to a local Ollama instance at `http://localhost:11434/v1`.
2.  **OpenAI**: Set `OPENAI_API_KEY` in `.env` to use OpenAI models.
3.  **Custom Local**: Set `OLLAMA_BASE_URL` to point to a custom local endpoint (this **overrides** `OPENAI_API_KEY` if both are present).

## Known Limitations
- **Processing**: Large file parsing is synchronous.
- **Memory**: Requires ~8GB+ RAM for 8B model + ChromaDB.
