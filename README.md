# Atlas HR Assistant — Local RAG Application

A local AI-powered HR knowledge assistant built using **Retrieval-Augmented Generation (RAG)**. The application allows employees to ask questions about company policies and receive answers grounded in an internal employee handbook, with document references for transparency.

## Project Overview

Atlas HR Assistant simulates an internal HR chatbot for a fictional company, Atlas Digital Solutions.

Instead of relying entirely on an LLM's pretrained knowledge, the application retrieves relevant information from a pre-indexed company handbook and uses that information to generate context-aware answers.

The system is designed to:
- Answer employee questions about company policies and procedures.
- Retrieve relevant information using semantic search.
- Generate concise, context-grounded responses.
- Display document references, including chapter, section and page.
- Indicate when relevant information cannot be found in the handbook.

## Architecture

The application follows a modular architecture:

**Streamlit Frontend → FastAPI Backend → RAG Pipeline**

The RAG pipeline consists of:

1. **Document Ingestion:** Extracts text and page information from PDF documents.
2. **Preprocessing:** Cleans and splits documents into manageable chunks while preserving chapter and section metadata.
3. **Embedding Generation:** Uses BGE-M3 to convert text into vector representations.
4. **Vector Storage:** Stores embeddings, document chunks and metadata in ChromaDB.
5. **Semantic Retrieval:** Finds relevant document chunks based on the employee's question.
6. **Answer Generation:** Uses Qwen3 to generate answers based on the retrieved context.

## Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend API | FastAPI |
| API Server | Uvicorn |
| LLM | Qwen3 4B |
| Embedding Model | BGE-M3 |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| Local Model Runtime | Ollama |
| Version Control | Git / GitHub |

## Project Structure

```text
AI-Research-Assistant/
│
├── app/
│   ├── main.py
│   └── frontend.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── ingestion/
│   │   ├── pdf_loader.py
│   │   └── indexing_pipeline.py
│   │
│   ├── preprocessing/
│   │   ├── document_processor.py
│   │   ├── chunker.py
│   │   └── text_cleaner.py
│   │
│   ├── embeddings/
│   │   └── embedder.py
│   │
│   ├── retrieval/
│   │   ├── chroma_store.py
│   │   └── search.py
│   │
│   └── generation/
│       ├── llm.py
│       └── rag_pipeline.py
│
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The structure above describes the main application modules; individual test files and additional project files may vary.*

## Getting Started

### 1. Prerequisites

- Python installed.
- Git.
- Ollama.
- Sufficient system memory to run the selected local models.

### 2. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd AI-Research-Assistant
```

### 3. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Download the required Ollama models

```bash
ollama pull qwen3:4b
ollama pull bge-m3
```

Make sure Ollama is running before starting the application.

### 6. Add and index the employee handbook

Place the PDF document in:

```text
data/raw/
```

Run the indexing pipeline:

```bash
python -m src.ingestion.indexing_pipeline
```

This extracts, processes, chunks and indexes the document in the persistent ChromaDB vector store.

### 7. Start the FastAPI backend

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 8. Start the Streamlit frontend

Open a second terminal, activate the virtual environment and execute:

```bash
python -m streamlit run app/frontend.py
```

The application will be available at:

`http://localhost:8501`

## Example Questions

Employees can ask questions such as:

- How many working hours are required per week?
- How many annual leave days do employees receive?
- What employee benefits are available?
- How do I request leave?

The assistant returns answers with references to the relevant handbook sections and pages.

## Key Features

- Local LLM inference using Ollama.
- Semantic document retrieval.
- Persistent vector storage.
- Section-aware document processing.
- Page-level source attribution.
- Context-grounded answer generation.
- Relevance filtering for unsupported questions.
- REST API integration.
- Interactive Streamlit chat interface.

## Design Considerations

**Grounded responses:** The LLM is instructed to use only information retrieved from the company handbook and avoid inventing company policies.

**Source transparency:** Retrieved chunks retain document metadata, allowing the application to identify the original chapter, section and page.

**Modular architecture:** Document ingestion, preprocessing, embeddings, retrieval and generation are separated into independent modules.

**Local execution:** Models and vector storage run locally, without requiring a paid external LLM API.

## Limitations

- The application currently uses a single fictional employee handbook.
- Model inference speed depends on available hardware.
- Local CPU inference may result in slower initial model loading.
- The current prototype does not include user authentication or role-based document access.
- The handbook is fictional and intended for demonstration purposes, not as an actual source of employment policy or legal advice.

## Future Improvements

- Support multiple company documents.
- Implement document access control and user authentication.
- Add document management for administrators.
- Improve retrieval and response performance.
- Implement streaming responses.
- Add automated evaluation of retrieval relevance and answer quality.
- Deploy the application to a server environment.

## Project Purpose

This project was developed as a practical exploration of Retrieval-Augmented Generation, local language models, vector databases and AI application architecture.

It demonstrates how traditional software engineering components can be integrated with modern AI technologies to build a document-grounded conversational application.

---

**Developed as a personal AI engineering portfolio project.**