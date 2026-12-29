"""Code shared by all lessons."""
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

ROOT = Path(__file__).parent
load_dotenv(ROOT / ".env")

_client = None


def client():
    global _client
    if _client is None:
        _client = genai.Client()  # reads GEMINI_API_KEY
    return _client


def embed(text):
    result = client().models.embed_content(model="gemini-embedding-2", contents=text)
    return result.embeddings[0].values


def embed_document(text):
    return embed("title: none | text: " + text)


def embed_question(question):
    return embed("task: question answering | query: " + question)


def similarity(a, b):  # cosine similarity
    dot = sum(x * y for x, y in zip(a, b))
    size_a = sum(x * x for x in a) ** 0.5
    size_b = sum(y * y for y in b) ** 0.5
    return dot / (size_a * size_b)


def generate(prompt, instruction):
    response = client().models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        contents=prompt,
        config=types.GenerateContentConfig(system_instruction=instruction),
    )
    return (response.text or "").strip()
