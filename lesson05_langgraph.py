"""Lesson 5: a graph that checks the answer and retries once."""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from common import generate
from lesson03_retrieval import search
from lesson04_rag import INSTRUCTION, format_sources


class State(TypedDict):
    question: str
    hits: list
    answer: str
    supported: bool
    attempts: int


def retrieve(state):
    # The second attempt looks at more chunks
    return {"hits": search(state["question"], top_k=2 + 2 * state["attempts"])}


def answer(state):
    prompt = f"Sources:\n{format_sources(state['hits'])}\n\nQuestion: {state['question']}"
    return {"answer": generate(prompt, INSTRUCTION), "attempts": state["attempts"] + 1}


def check(state):
    prompt = f"Sources:\n{format_sources(state['hits'])}\n\nAnswer: {state['answer']}"
    verdict = generate(prompt, "Is every claim in the answer supported by the "
                               "sources? Reply with only YES or NO.")
    return {"supported": verdict.upper().startswith("YES")}


def next_step(state):
    if state["supported"] or state["attempts"] >= 2:  # never loop forever
        return END
    return "retrieve"


builder = StateGraph(State)
builder.add_node("retrieve", retrieve)
builder.add_node("answer", answer)
builder.add_node("check", check)
builder.add_edge(START, "retrieve")
builder.add_edge("retrieve", "answer")
builder.add_edge("answer", "check")
builder.add_conditional_edges("check", next_step, ["retrieve", END])
graph = builder.compile()


def run(question):
    return graph.invoke({"question": question, "hits": [], "answer": "",
                         "supported": False, "attempts": 0})


if __name__ == "__main__":
    result = run(input("Question: "))
    print("\n" + result["answer"])
    print("Passed check:", result["supported"], "| Attempts:", result["attempts"])
