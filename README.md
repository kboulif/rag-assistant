# RAG Assistant

A production-style Retrieval-Augmented Generation (RAG) assistant.

The goal is not a demo notebook, but a service built the way it would run in production: API, tests, containers, evaluation, monitoring and cloud deployment.

## Status

🚧 Work in progress.

## Milestones

- [x] **v0.1 — Service skeleton:** FastAPI app with health check
- [ ] **v0.2 — Production-ready API:** typed endpoints, unit tests, Docker image
- [ ] **v0.3 — Retrieval pipeline:** embeddings, pgvector, grounded answers with sources
- [ ] **v0.4 — Agentic RAG:** LangGraph agent, tools exposed through MCP
- [ ] **v0.5 — Quality:** offline evaluation with Ragas, tracing with Langfuse
- [ ] **v1.0 — Deployed:** CI/CD with GitHub Actions, live on Cloud Run

## Stack

Python · FastAPI

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev app/main.py
```

Then open http://127.0.0.1:8000/health and http://127.0.0.1:8000/docs

## Author

Kaoutar Boulif — Machine Learning Engineer
[LinkedIn](https://www.linkedin.com/in/kaoutarboulif/)
