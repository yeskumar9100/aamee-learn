"""Lesson 1: compare texts by meaning."""
from common import embed_document, embed_question, similarity

notes = [
    "Students must have 75% attendance to write exams.",
    "The library closes at 8 PM.",
    "The hostel fee is paid every semester.",
]

q = embed_question("How often should I be present in class?")
for note in notes:
    print(round(similarity(q, embed_document(note)), 3), note)
