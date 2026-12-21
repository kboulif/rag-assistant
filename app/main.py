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


import joblib

IRIS_CLASSES = ["setosa", "versicolor", "virginica"]
model = joblib.load("models/iris.joblib")


class IrisFeatures(BaseModel):
    sepal_length: float = Field(gt=0, le=10)
    sepal_width: float = Field(gt=0, le=10)
    petal_length: float = Field(gt=0, le=10)
    petal_width: float = Field(gt=0, le=10)


class PredictResponse(BaseModel):
    species: str
    probability: float


@app.post("/predict")
def predict(features: IrisFeatures) -> PredictResponse:
    x = [[
        features.sepal_length,
        features.sepal_width,
        features.petal_length,
        features.petal_width,
    ]]
    proba = model.predict_proba(x)[0]
    best = int(proba.argmax())
    return PredictResponse(
        species=IRIS_CLASSES[best],
        probability=round(float(proba[best]), 3),
    )
