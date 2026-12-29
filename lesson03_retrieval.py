"""Lesson 3: save vectors once, then search them."""
import hashlib
import json

from common import ROOT, embed_document, embed_question, similarity
from lesson02_chunking import chunk_text

INDEX = ROOT / "index.json"


def build_index():
    text = (ROOT / "data" / "college_rules.txt").read_text(encoding="utf-8")
    chunks = chunk_text(text)
    fingerprint = hashlib.sha256(json.dumps(chunks).encode()).hexdigest()

    # Reuse saved vectors unless the chunks changed (saves API quota)
    if INDEX.exists():
        saved = json.loads(INDEX.read_text(encoding="utf-8"))
        if saved["fingerprint"] == fingerprint:
            return saved["items"]

    items = [{"id": i, "text": c, "vector": embed_document(c)}
             for i, c in enumerate(chunks, 1)]
    INDEX.write_text(json.dumps({"fingerprint": fingerprint, "items": items}),
                     encoding="utf-8")
    return items


def search(question, top_k=3):
    q = embed_question(question)
    scored = [(similarity(q, item["vector"]), item) for item in build_index()]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [{"id": item["id"], "text": item["text"], "score": score}
            for score, item in scored[:top_k]]


if __name__ == "__main__":
    for hit in search(input("Question: ")):
        print(round(hit["score"], 3), f"[{hit['id']}]", hit["text"])
