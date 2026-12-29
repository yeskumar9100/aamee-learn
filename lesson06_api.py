"""Lesson 6: put the graph behind a web API."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from lesson05_langgraph import run

app = FastAPI(title="AaMee Learn")


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500)


@app.post("/ask")
def ask(body: Question):
    try:
        result = run(body.question)
    except Exception as error:
        print("Error:", error)  # details stay on the server
        raise HTTPException(503, "The AI service failed. Try again later.")
    return {
        "answer": result["answer"],
        "supported": result["supported"],
        "sources": [{"id": h["id"], "text": h["text"]} for h in result["hits"]],
    }
