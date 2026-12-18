\# AI Document Summarizer \& Q\&A (RAG)



An end-to-end Retrieval-Augmented Generation (RAG) web application that allows users to upload multi-format documents (\*\*PDF, DOCX, TXT\*\*), generate concise summaries, ask context-aware questions with full visibility into retrieved source chunks, and export results as \*\*PDF\*\* or \*\*JSON\*\*.



\## Tech Stack

\- \*\*Backend:\*\* FastAPI, Python 3.12, PyMuPDF, python-docx, ReportLab

\- \*\*Vector Search \& Embeddings:\*\* FAISS (`IndexFlatL2`), Sentence-Transformers (`all-MiniLM-L6-v2`, 384-dim)

\- \*\*LLM:\*\* Google Gemini API (`gemini-3.5-flash-lite`)

\- \*\*Frontend:\*\* Streamlit



\## Architecture

`Document Upload (PDF/DOCX/TXT)` → `Text Extraction \& Chunking` → `Local Embeddings (all-MiniLM-L6-v2)` → `FAISS Vector Index` → `Top-k Retrieval` → `Google Gemini Response` → `PDF / JSON Export`



\## Screenshots

| RAG Q\&A Interface | Document Summary |

| :---: | :---: |

| !\[RAG Q\&A](assets/qa\_demo.png) | !\[Summary](assets/summary\_demo.png) |



| Exported Outputs / FastAPI Docs |

| :---: |

| !\[FastAPI Docs](assets/fastapi\_docs.png) |



\## Quickstart (Local Setup)



1\. \*\*Clone the repository\*\*

&#x20;  ```bash

&#x20;  git clone \[https://github.com/pranavb1041/AI-Document-Summarizer.git](https://github.com/pranavb1041/AI-Document-Summarizer.git)

&#x20;  cd AI-Document-Summarizer

