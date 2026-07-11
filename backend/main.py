from fastapi import FastAPI
from pydantic import BaseModel

from backend.rag import ask_financial_assistant

app = FastAPI(
    title="Financial AI Assistant",
    version="1.0"
)


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Financial AI Assistant API Running"
    }


@app.post("/ask")
def ask(data: Question):

    answer = ask_financial_assistant(data.question)

    return {
        "question": data.question,
        "answer": answer
    }