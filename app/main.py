from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import run_agent


app = FastAPI(
    title="Enterprise Knowledge Copilot",
    description="Agentic RAG assistant for enterprise knowledge",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():

    return {
        "message": "Enterprise Knowledge Copilot is running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    response, documents = run_agent(
        request.question
    )

    sources = []

    for doc in documents:

        sources.append({
            "source": doc.metadata.get(
                "source",
                "unknown"
            ),
            "content": doc.page_content
        })

    return {
        "answer": response.content,
        "sources": sources
    }