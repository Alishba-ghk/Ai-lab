import json, re

def words_of(text):
    return [m.span() for m in re.finditer(r"\S+", text)]

def windows(text, size=40, overlap=0):
    """Fixed word windows; returns (start, end) character offsets."""
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("Need size > 0 and 0 <= overlap < size")
    w, spans, i = words_of(text), [], 0
    while i < len(w):
        part = w[i:i + size]
        spans.append((part[0][0], part[-1][1]))
        if i + size >= len(w):
            break
        i += size - overlap
    return spans

def sentence_chunks(text, size=40):
    """Pack whole sentences up to the word budget; split only too-long sentences."""
    spans, current = [], None
    for m in re.finditer(r"[^.!?]+[.!?]*", text):
        sentence = m.group().strip()
        if not sentence:
            continue
        start = m.start() + len(m.group()) - len(m.group().lstrip())
        end = start + len(sentence)
        if current and len(text[current[0]:end].split()) <= size:
            current = (current[0], end)
            continue
        if current:
            spans.append(current)
            current = None
        if len(sentence.split()) > size:
            spans += [(start + a, start + b) for a, b in windows(sentence, size)]
        else:
            current = (start, end)
    if current:
        spans.append(current)
    return spans

STRATEGIES = {"window_o0": lambda t: windows(t, 40, 0),
              "window_o10": lambda t: windows(t, 40, 10),
              "sentence": lambda t: sentence_chunks(t, 40)}

def build_records(docs, strategy):
    return [{"id": f"{d['id']}#{n}", "doc": d["id"], "source": "corpus.json",
             "start": a, "end": b, "text": d["text"][a:b]}
            for d in docs for n, (a, b) in enumerate(STRATEGIES[strategy](d["text"]))]

if __name__ == "__main__":
    docs = json.load(open("corpus.json", encoding="utf-8"))
    queries = json.load(open("queries.json", encoding="utf-8"))
    for name in STRATEGIES:
        r = build_records(docs, name)
        sizes = [len(x["text"].split()) for x in r]
        total = sum(len(d["text"].split()) for d in docs)
        kept = sum(any(x["doc"] == q["doc"] and q["evidence"] in x["text"] for x in r)
                   for q in queries if q["doc"])
        print(f"{name}: chunks={len(r)} min={min(sizes)} max={max(sizes)} "
              f"repeated_words={sum(sizes) - total} evidence_intact={kept}/8")
    print("Empty text:", windows(""), sentence_chunks(""))
    print("Short doc:", windows("Short note."), sentence_chunks("Short note."))
    try:
        windows("a b c", 3, 3)
    except ValueError as e:
        print("Invalid overlap:", e)
    long = "word " * 25 + "end."
    print("Long sentence, budget 10:", [len(long[a:b].split()) for a, b in sentence_chunks(long, 10)])
    abbr = "Ask Dr. Khan today."
    print("Abbreviation:", [abbr[a:b] for a, b in sentence_chunks(abbr, 2)])
