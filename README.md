# Ask Habilelabs

An internal Q&A RAG assistant built for **Week 3 — Agentic AI Course (RAG Project: Ask Habilelabs)** using a **100% open-source, local-first stack** (no paid APIs or API keys required).

## What It Does

- Answers factual questions grounded in the provided Habilelabs corpus with `[source:page]` citations.
- Politely refuses when the answer is not present in the corpus.
- Calls a `get_project(project_id)` tool (backed by a mock JSON API) for project-specific questions.
- Handles follow-up questions within a session using short-term memory of the last **3 turns**.

## Stack (100% Open Source)

| Component | Tool / Model |
| --- | --- |
| Language | Python 3.11 |
| Local LLM | `llama3.1:8b` via [Ollama](https://ollama.com) |
| RAG Framework | LlamaIndex (Apache 2.0) |
| Embeddings | `BAAI/bge-small-en-v1.5` via `sentence-transformers` |
| Vector Database | Chroma (`chromadb`) |
| Reranker | `BAAI/bge-reranker-base` |
| Document Parsing | Unstructured (`unstructured[pdf,docx]`) |
| UI | Streamlit |

## Installation

### 1. Pull the Local LLM with Ollama

Install [Ollama](https://ollama.com), then pull Llama 3.1 8B:

```bash
ollama pull llama3.1:8b
```

### 2. Set Up the Python Environment

```bash
python3.11 -m venv .env
source .env/bin/activate
pip install -r requirements.txt
```

## Project Structure

```text
ask-habilelabs/
├── data/
│   ├── raw/
│   │   ├── hr_policies/        # HR Policies Handbook & E&C Policy PDFs
│   │   └── public_dataset/     # Public dataset (to be added)
│   └── processed/              # Cleaned/chunked outputs
├── src/
│   ├── ingestion/              # Document loading, cleaning, and chunking
│   ├── retrieval/              # Embeddings, Chroma vector store, reranking
│   ├── agent/                  # RAG prompt, get_project tool, 3-turn memory
│   └── evaluation/             # Eval runner and scoring
├── evals/                      # 20 Q&A golden set + saved eval report
├── tests/                      # Unit/integration tests
├── requirements.txt
├── ASK_HABILELABS.md           # Detailed project status tracker
└── README.md
```

## How to Ingest

> **Status:** In progress (Day 1). Currently `src/ingestion/loader.py` contains an initial `pypdf` prototype and `test_unstructured.py` contains an Unstructured extraction experiment.

To run the current extraction experiment:

```bash
source .env/bin/activate
python test_unstructured.py
```

*(This section will be updated with the single production ingestion command once the Unstructured + LlamaIndex chunking and Chroma indexing pipeline is finalized.)*

## How to Run the Demo

> **Status:** Not yet built (planned for Day 3–4).

Once the Streamlit app is implemented, run:

```bash
source .env/bin/activate
streamlit run app.py
```

## Evaluation

> **Status:** Not yet built (planned for Day 5).

The evaluation suite will live in `evals/` with 20 Q&A pairs (easy, medium, and out-of-scope), an evaluation script in `src/evaluation/`, a saved report with pass rate and per-question breakdown (target `>= 70%`), and a 1-page `REFLECTION.md`.

## Current Progress

- [x] Local environment (Python 3.11, `.env`, Ollama + `llama3.1:8b`, core packages)
- [x] Initial HR policy PDFs added to `data/raw/hr_policies/`
- [x] Document parsing experiments (`pypdf` vs `unstructured`)
- [ ] Day 1: Production Unstructured loader, cleaning, recursive chunking (~500 tokens, ~10% overlap)
- [ ] Day 2: `BAAI/bge-small-en-v1.5` embeddings + Chroma collection + `query_topk`
- [ ] Day 3: Grounded RAG flow with citations, refusal handling, and Streamlit UI
- [ ] Day 4: `BAAI/bge-reranker-base`, `get_project(project_id)` tool, 3-turn short-term memory
- [ ] Day 5: 20 Q&A eval set, eval script + report, and `REFLECTION.md`
