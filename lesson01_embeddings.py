import math

from dotenv import load_dotenv
from google import genai


load_dotenv()
client = genai.Client()


def embed(text: str) -> list[float]:
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
    )
    return response.embeddings[0].values


def similarity(a: list[float], b: list[float]) -> float:
    dot_product = math.fsum(x * y for x, y in zip(a, b))
    magnitude_a = math.sqrt(math.fsum(x * x for x in a))
    magnitude_b = math.sqrt(math.fsum(y * y for y in b))
    return dot_product / (magnitude_a * magnitude_b)


notes = [
    "Plants use sunlight to make food through photosynthesis.",
    "The Earth revolves around the Sun once each year.",
    "A vector is a list of numbers that can represent meaning.",
]
question = "How do plants make their own food?"

q = embed(question)
print(len(q), q[:5])

ranked_notes = sorted(
    ((similarity(q, embed(note)), note) for note in notes),
    reverse=True,
)

for score, note in ranked_notes:
    print(f"{score:.3f}  {note}")
