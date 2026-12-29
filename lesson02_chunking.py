"""Lesson 2: split a long document into overlapping pieces."""
from common import ROOT


def chunk_text(text, size=40, overlap=10):
    """size and overlap are counted in words."""
    words = text.split()
    chunks = []
    for start in range(0, len(words), size - overlap):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return chunks


if __name__ == "__main__":
    text = (ROOT / "data" / "college_rules.txt").read_text(encoding="utf-8")
    for number, chunk in enumerate(chunk_text(text), 1):
        print(f"\n--- Chunk {number} ---\n{chunk}")

# Try: change size and overlap. What happens to sentences at the edges?
