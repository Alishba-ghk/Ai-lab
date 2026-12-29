import argparse
from lab6_search import Retriever

def F(i, q, a, s):
    return {"id": i, "question": q, "answer": a, "source": s}

FAQ = [
    F("faq:password", "How do I reset my password?", "Use the recovery link on the login page.", "it_help.txt"),
    F("faq:submit", "Where do I submit my assignment?", "Use the assignment upload page in the learning portal.", "assessment.txt"),
    F("faq:late", "Can illness justify a late submission?", "Request an extension with medical evidence before the deadline.", "handbook.txt"),
    F("faq:books", "How many books can I borrow?", "Four books for fourteen days (synthetic rule).", "library.txt"),
    F("faq:fee", "When is the tuition fee due?", "Within the first two weeks of the semester (synthetic rule).", "fees.txt"),
]

def build_bot(backend="tfidf"):
    return Retriever([dict(r, text=r["question"] + " " + r["answer"]) for r in FAQ], backend)

def reply(engine, query):
    if not query.strip():
        return "Please enter a question."
    for r in FAQ:
        if query.strip().casefold() == r["question"].casefold():
            return r["answer"] + " [source: " + r["source"] + "]"
    hits = engine.search(query)
    if not hits:
        return "No matching FAQ. Please contact the help desk."
    lines = ["Possible matches; choose or rephrase your question:"]
    lines += [f"{r['question']} (similarity {s:.3f})" for r, s in hits]
    return "\n".join(lines)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--backend", choices=["tfidf", "embedding"], default="tfidf")
    engine = build_bot(parser.parse_args().backend)
    print("FAQ assistant. Type exit to stop.")
    while True:
        try:
            query = input("You: ")
        except (EOFError, KeyboardInterrupt):
            break
        if query.strip().lower() == "exit":
            break
        print("Bot:", reply(engine, query))
