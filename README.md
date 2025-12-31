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

## Future Enhancements

### Security & Safety
- **Input Validation**: Add comprehensive validation for file uploads, folder names, and query inputs
- **File Security**: Implement file size limits (e.g., 10MB), content type validation, and upload security checks
- **CORS Configuration**: Make CORS origins configurable via environment variables for production deployment
- **Environment Security**: Add security headers and ensure proper environment variable handling

### Code Quality & Reliability
- **Health Check**: Add `/health` endpoint for monitoring application status
- **Error Handling**: Implement proper logging with Python logging module and structured error responses
- **Re-indexing**: Add functionality to rebuild vector index for existing documents
- **Testing**: Expand test coverage to include query functionality, error cases, and integration tests

### Performance & Optimization
- **Async Processing**: Make PDF parsing asynchronous to prevent blocking for large files
- **Smart Chunking**: Implement token-based chunking instead of character-based for better semantic splitting
- **Caching**: Add response caching and embedding caching for improved performance
- **Batching**: Implement batch processing for multiple documents and embeddings

### User Experience
- **Configuration UI**: Add web interface for managing LLM providers, chunk settings, and system configuration
- **Frontend Environment**: Make API_BASE configurable via environment variables in frontend
- **Advanced Features**: Support for multi-language documents, document versioning, and advanced search filters
