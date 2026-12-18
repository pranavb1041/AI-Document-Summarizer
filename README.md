<div align="center">

# 📄 AI Document Summarizer & Q&A (RAG)

**An end-to-end Retrieval-Augmented Generation (RAG) web application that transforms static PDF, DOCX, and TXT documents into interactive knowledge bases with transparent source grounding and automated PDF/JSON exports.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Store-00599C?style=for-the-badge)
![HuggingFace](https://img.shields.io/badge/all--MiniLM--L6--v2-Embeddings-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-LLM-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![ReportLab](https://img.shields.io/badge/ReportLab-PDF%20Export-2C3E50?style=for-the-badge)

[Overview](#overview--initial-requirements) • [Screenshots](#screenshots) • [Architecture](#how-it-works-architecture) • [Sample Files](#sample-inputs--exports) • [Build Steps](#how-this-project-was-built-step-by-step) • [Tech Stack](#complete-tech-stack) • [Quickstart](#quickstart-run-locally) • [Connect](#connect)

</div>

---

## Overview & Initial Requirements

Reading long reports, policy documents, or quarterly performance PDFs manually is slow and error-prone. This project was built to solve that by providing a fast, local-first document intelligence tool with the following core requirements:

* **Multi-Format Support:** Ingest `.pdf`, `.docx`, `.doc`, and `.txt` files seamlessly.
* **Cost-Efficient Local Embeddings:** Generate semantic vectors locally on CPU (`all-MiniLM-L6-v2`) to avoid paying for external embedding APIs.
* **Zero Hallucination Transparency:** Show the exact retrieved text chunks (`Chunk 1`, `Chunk 2`, etc.) behind every answer so users can verify the AI's response against the source document.
* **Clean Decoupled Architecture:** Separate the REST API backend (FastAPI) from the interactive frontend (Streamlit) so the API can easily power other apps later.
* **One-Click Exports:** Allow users to download Q&A responses as structured **JSON** and document summaries as formatted **PDFs**.

---

## Screenshots

| 1. Upload Document & Ask Question | 2. Document Summary |
| :---: | :---: |
| ![Upload and Question](assets/01_upload_and_question.png) | ![Document Summary](assets/02_document_summary.png) |

| 3. RAG Q&A Answer | 4. Retrieved Context Chunks |
| :---: | :---: |
| ![RAG QA Demo](assets/03_qa_answer_demo.png) | ![Retrieved Context Chunks](assets/04_retrieved_context_chunks.png) |

| 5. FastAPI Swagger Documentation (`/docs`) |
| :---: |
| ![FastAPI Docs](assets/05_fastapi_docs.png) |

---

## How It Works (Architecture)

```mermaid
flowchart LR
    A[User Uploads PDF / DOCX / TXT] --> B[Streamlit Frontend :8501]
    B -->|POST /api/upload| C[FastAPI Backend :8000]
    C --> D[Text Extraction & Chunking<br/>PyMuPDF / python-docx]
    D --> E[Local Embeddings<br/>all-MiniLM-L6-v2 384-dim]
    E --> F[(FAISS Vector Index<br/>IndexFlatL2)]
    G[User Question / Summary Prompt] -->|POST /api/query or /api/summarize| C
    C --> H[Top-k Similarity Search]
    F --> H
    H --> I[Google Gemini API]
    I --> J[Answer + Retrieved Context Chunks]
    J --> B
    B -->|POST /api/download/pdf| K[ReportLab PDF / JSON Export]
```

### What Runs Under What
* **Frontend (`streamlit_app.py`):** Runs on `http://localhost:8501`. Handles file uploads, user tabs (**Ask Questions (RAG)** and **Summarize Document**), expandable chunk visibility, and **Download JSON / Download PDF** buttons.
* **Backend API (`app/main.py`):** Runs on `http://127.0.0.1:8000` via **Uvicorn**. Coordinates all routes (`/api/upload`, `/api/query`, `/api/summarize`, `/api/download/pdf`) and exposes interactive Swagger docs at `/docs`.
* **Document Processing (`app/core/utils.py`):** Extracts text using **PyMuPDF** / **python-docx**, splits text into overlapping chunks, and builds downloadable PDF reports with **ReportLab**.
* **Embedding & Vector Search (`app/models/embeddings.py`):** Loads **`all-MiniLM-L6-v2`** (384-dimensional vectors) via `sentence-transformers` and stores/queries embeddings in **FAISS**.
* **LLM Generation (`app/models/llm.py`):** Sends the user prompt + retrieved FAISS context chunks to the **Google Gemini API** (key loaded securely via `.env`).

---

## Sample Inputs & Exports

Click any file below to inspect the real input report and generated outputs in the [`samples/`](samples/) folder:

* **Sample Input Report:** [`Q1-2020-Quarterly-Performance-Report.pdf`](samples/Q1-2020-Quarterly-Performance-Report.pdf)
* **Generated Summary (PDF):** [`document_summary.pdf`](samples/document_summary.pdf)
* **Generated Q&A Output (JSON):** [`qa_result.json`](samples/qa_result.json)

---

## How This Project Was Built (Step-by-Step)

1. **Environment & Project Structure Setup:** Created a clean Python 3.12 virtual environment (`venv`), configured `.gitignore` and `.env.example` to keep API keys and cached files out of GitHub, and organized the backend into `app/core/` and `app/models/`.
2. **Document Ingestion & Chunking:** Implemented multi-format parsing (PDF, DOCX, TXT) and text chunking so large documents fit cleanly into semantic search and LLM context windows.
3. **Local Vector Indexing:** Integrated `all-MiniLM-L6-v2` embeddings with **FAISS** to index uploaded documents locally and retrieve the most relevant chunks in milliseconds.
4. **FastAPI REST Backend:** Built modular endpoints (`/api/upload`, `/api/query`, `/api/summarize`, `/api/download/pdf`) and verified request/response schemas using Swagger UI (`/docs`).
5. **Gemini LLM Integration:** Connected retrieved FAISS context chunks to **Google Gemini** to generate accurate, grounded answers and concise summaries.
6. **Streamlit UI & Export Integration:** Built a two-tab web interface featuring document indexing status, expandable retrieved context chunks, and instant **JSON** and **PDF** download buttons.
7. **End-to-End Testing & Documentation:** Tested the full pipeline with a real report (`Q1-2020-Quarterly-Performance-Report.pdf`), exported sample outputs, captured full UI/API screenshots, and structured the repository cleanly into `app/`, `assets/`, and `samples/`.

---

## Complete Tech Stack

| Layer | Technologies Used |
| :--- | :--- |
| **Language** | Python 3.12 |
| **Backend API** | FastAPI, Uvicorn, Pydantic |
| **Frontend UI** | Streamlit, Requests |
| **Document Parsing** | PyMuPDF (`fitz`), `python-docx` |
| **Embeddings & Vector DB** | Sentence-Transformers (`all-MiniLM-L6-v2`, 384-dim), FAISS (`IndexFlatL2`) |
| **LLM** | Google Gemini API |
| **Export & Reporting** | ReportLab (PDF), JSON |
| **Configuration** | `python-dotenv`, `.gitignore`, `.env.example` |

---

## Repository Structure

```text
AI-Document-Summarizer/
├── app/
│   ├── core/
│   │   ├── __init__.py
│   │   └── utils.py          # Document parsing, chunking, PDF export
│   ├── models/
│   │   ├── __init__.py
│   │   ├── embeddings.py     # all-MiniLM-L6-v2 & FAISS indexing
│   │   └── llm.py            # Google Gemini API integration
│   ├── __init__.py
│   └── main.py               # FastAPI server & API routes
├── assets/                   # UI & FastAPI Swagger screenshots
├── samples/                  # Sample input PDF + exported PDF/JSON outputs
├── .env.example              # Environment variable template
├── .gitignore                # Excludes venv, .env, __pycache__, temp files
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
└── streamlit_app.py          # Streamlit frontend application
```

---

## Quickstart (Run Locally)

### 1. Clone the repository
```bash
git clone https://github.com/pranavb1041/AI-Document-Summarizer.git
cd AI-Document-Summarizer
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key
Copy `.env.example` to `.env` and add your key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 5. Start the FastAPI Backend (Terminal 1)
```bash
uvicorn app.main:app
```
Swagger API docs will be available at **`http://127.0.0.1:8000/docs`**.

### 6. Start the Streamlit Frontend (Terminal 2)
```bash
streamlit run streamlit_app.py
```
The web app will open automatically at **`http://localhost:8501`**.

---

## Challenges & What I Learned

* **Local vs. Paid Embeddings:** Switched to `all-MiniLM-L6-v2` (384-dim) locally in FAISS to eliminate external embedding API costs and keep document retrieval fast on CPU.
* **Hallucination Control:** Exposed the exact FAISS retrieved chunks (`Chunk 1`, `Chunk 2`, etc.) directly inside the Streamlit UI so users can verify Gemini's answers against the source text.
* **Decoupled Backend:** Separated the FastAPI REST server from the Streamlit frontend so the backend API can easily be reused by other web or mobile clients.

---

## Future Improvements

* Add hybrid search (combining BM25 keyword matching with FAISS vector similarity) for stronger keyword recall.
* Containerize the FastAPI backend and Streamlit frontend using Docker and `docker-compose` for one-command deployment.
* Add user authentication and persistent vector storage (e.g., ChromaDB or Pinecone) to support multi-user sessions.

---

## Connect

**Pranav Bhandwalkar**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pranav-bhandwalkar/)
[![GitHub](https://img.shields.io/badge/GitHub-pranavb1041-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/pranavb1041)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit%20Site-00C7B7?style=for-the-badge&logo=netlify&logoColor=white)](https://pranav-bhandwalkar-portfolio.netlify.app/)
