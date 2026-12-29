import json
from lab6_search import Retriever
from task2_chunks import build_records

STRATEGY, BACKEND = "window_o10", "tfidf"   # chosen using development queries only
engine = Retriever(build_records(json.load(open("corpus.json", encoding="utf-8")), STRATEGY), BACKEND)

def evidence(query):
    if not query.strip():
        return "Please enter a question."
    hits = [(r, s) for r, s in engine.search(query) if s > 0]
    if not hits:
        return "No matching evidence. Please contact the help desk."
    lines = ["Candidate evidence (not a verified answer). Check that it applies to you:"]
    lines += [f"{n}. {r['id']} [{r['start']}:{r['end']}] score={s:.3f}\n   {r['text']}"
              for n, (r, s) in enumerate(hits, 1)]
    return "\n".join(lines)

if __name__ == "__main__":
    print("Document assistant. Type exit to stop.")
    while True:
        try:
            q = input("You: ")
        except (EOFError, KeyboardInterrupt):
            break
        if q.strip().lower() == "exit":
            break
        print(evidence(q))
