# AaMee Learn

Small lessons that build a RAG system step by step.

## Setup (Windows PowerShell, inside this folder)

    py -3.11 -m venv .venv
    .\.venv\Scripts\python -m pip install -r requirements.txt
    copy .env.example .env      # skip if you already have .env

Put your key in `.env`.

## Run

| Lesson | Concept | Command |
|---|---|---|
| 1 | Embeddings | `.\.venv\Scripts\python lesson01_embeddings.py` |
| 2 | Chunking | `.\.venv\Scripts\python lesson02_chunking.py` |
| 3 | Retrieval | `.\.venv\Scripts\python lesson03_retrieval.py` |
| 4 | RAG | `.\.venv\Scripts\python lesson04_rag.py` |
| 5 | LangGraph | `.\.venv\Scripts\python lesson05_langgraph.py` |
| 6 | API | `.\.venv\Scripts\python -m uvicorn lesson06_api:app --reload`, then open http://localhost:8000/docs |
| 7 | Evaluation | `.\.venv\Scripts\python lesson07_evaluation.py` |

Use sample data only on the free tier. Lesson 6 has no login: run it locally only.
