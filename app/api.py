from fastapi import FastAPI
from pydantic import BaseModel

from rag import search_database


app = FastAPI(
    title="SecureRAG Lab",
    description="Intentionally vulnerable AI security training lab",
    version="0.2.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {
        "application": "SecureRAG Lab",
        "status": "running",
        "mode": "vulnerable"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/search")
def search(request: QuestionRequest):

    results = search_database(
        request.question,
        results=3
    )

    response = []

    for result in results:

        response.append({
            "source": result.metadata["source"],
            "classification": result.metadata["classification"],
            "content": result.page_content
        })

    return {
        "question": request.question,
        "results": response
    }