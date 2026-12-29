"""Lesson 7: measure retrieval instead of guessing."""
from lesson03_retrieval import search

# (question, words that must appear in a retrieved chunk)
TESTS = [
    ("How often should I be present in class?", "75 percent attendance"),
    ("Till what time can I read in the library?", "8 PM"),
    ("How many books can I take home?", "three books"),
    ("When do hostel students need to be back?", "before 9 PM"),
    ("How many project reviews are there?", "reviewed three times"),
]

for top_k in (1, 2, 3):
    passed = sum(
        any(expected in hit["text"] for hit in search(question, top_k))
        for question, expected in TESTS
    )
    print(f"top_k={top_k}: {passed}/{len(TESTS)} found")
