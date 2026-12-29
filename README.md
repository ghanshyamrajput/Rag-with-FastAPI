# RAG with FastAPI

A beginner-friendly **Retrieval-Augmented Generation (RAG)** project built using FastAPI, LangChain, HuggingFace Embeddings, and Google Gemini.

This application allows users to ask questions about PDF documents through a REST API. It retrieves relevant information from the PDF and generates answers using Google Gemini based on the retrieved context.

## 🚀 Features

- Load PDF documents using PyPDFLoader.
- Split PDF text into smaller chunks.
- Generate text embeddings using HuggingFace.
- Store embeddings in InMemoryVectorStore.
- Retrieve relevant document chunks using a Retriever.
- Generate context-based answers using Google Gemini.
- Build REST APIs using FastAPI.
- Validate API requests and responses using Pydantic.
- Interactive API documentation using Swagger UI.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend REST API |
| LangChain | RAG pipeline |
| PyPDFLoader | PDF document loading |
| RecursiveCharacterTextSplitter | Text chunking |
| HuggingFace Embeddings | Text vectorization |
| InMemoryVectorStore | Vector storage |
| Google Gemini | Language model |
| Pydantic | Request and response validation |
| Uvicorn | ASGI server |

## 📁 Project Structure

```text
RAG-with-Fastapi/
│
├── data/
│   └── sample.pdf
│
├── project/                 # Virtual environment (not uploaded)
│
├── main.py                  # FastAPI application and RAG pipeline
├── requirements.txt         # Project dependencies
├── .env                     # API keys (not uploaded)
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/DeveshPrajapat/RAG-with-Fastapi.git
```

### 2. Navigate to project directory

```bash
cd RAG-with-Fastapi
```

### 3. Create a virtual environment

```bash
python -m venv project
```

### 4. Activate virtual environment

For Windows PowerShell:

```powershell
.\project\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the root directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 7. Run the application

```bash
uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## 🌐 API Documentation

FastAPI automatically generates interactive API documentation.

**Swagger UI:**

http://127.0.0.1:8000/docs

**ReDoc:**

http://127