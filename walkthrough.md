# Simple RAG Tool - Walkthrough

## 1. Backend Setup
The backend is built with FastAPI and uses SQLite + ChromaDB.

1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```
2.  (Optional) Create and activate a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Run the server:
    ```bash
    uvicorn app.main:app --reload
    ```
    The API will be available at [http://localhost:8000](http://localhost:8000).

## 2. Frontend Setup
The frontend is a React app using Vite.

1.  Navigate to the `frontend` directory:
    ```bash
    cd frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Start the development server:
    ```bash
    npm run dev
    ```
    The UI will be available at [http://localhost:5173](http://localhost:5173).

## 3. Usage Guide
1.  **Create a Subject Folder**: Use the "+" button in the sidebar to create a folder (e.g., "Finance").
2.  **Upload PDFs**: Select the folder, click "Upload PDF" and choose a file.
    *   *Note*: Uploads are processed in the background. The status will show "processing" initially and update to "indexed" once complete. Only `.pdf` files are accepted.
3.  **Chat**: Type your question in the chat box. The system will retrieve relevant chunks and answer.
    *   *Note*: The system is designed with **Smart Defaults**:
        *   If `OPENAI_API_KEY` is present, it uses OpenAI.
        *   If not, it defaults to trying a local Ollama instance at `http://localhost:11434/v1`.
        *   You can customize this by setting `OLLAMA_BASE_URL` in your environment.

## 4. Testing
We have added automated tests for the backend to ensure stability.

1.  **Run Backend Tests**:
    ```bash
    cd backend
    source ../venv/bin/activate  # Activate virtual environment
    python3 -m pytest tests
    ```
    You should see `tests/test_api_smoke.py .. [100%]`.

2.  **Verify Frontend Build**:
    ```bash
    cd frontend
    npm run build
    ```
    This ensures the React application compiles without errors.

