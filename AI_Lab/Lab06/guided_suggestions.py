import sys
from guided_chatbot import build_bot
backend = "embedding" if "embedding" in sys.argv else "tfidf"
engine = build_bot(backend)
print("Suggested questions:")
for record, score in engine.search("assignment upload", k=3):
    if backend == "embedding" or score > 0:
        print(record["question"], f"({score:.3f})")
