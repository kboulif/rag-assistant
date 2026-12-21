from fastapi import FastAPI

app = FastAPI(title="RAG Assistant")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/search")
def search(q: str, limit: int = 3) -> dict:
    return {"query": q, "limit": limit, "results": []}


from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    top_k: int = Field(default=3, ge=1, le=10)


class AskResponse(BaseModel):
    question: str
    answer: str
    top_k: int


@app.post("/ask")
def ask(request: AskRequest) -> AskResponse:
    return AskResponse(
        question=request.question,
        answer="Not implemented yet.",
        top_k=request.top_k,
    )
