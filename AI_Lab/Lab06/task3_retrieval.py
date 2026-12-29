import csv, json, time, importlib.util
from lab6_search import Retriever
from task2_chunks import build_records, STRATEGIES
from guided_metrics import retrieval_metrics

docs = json.load(open("corpus.json", encoding="utf-8"))
queries = json.load(open("queries.json", encoding="utf-8"))
backends = ["tfidf"]
if importlib.util.find_spec("sentence_transformers"):
    backends.append("embedding")
    t = time.perf_counter()
    model = Retriever([{"text": "warm up"}], "embedding").model
    print(f"Model load time: {time.perf_counter() - t:.2f}s")
    for s in STRATEGIES:
        n = max(len(model.tokenizer(r["text"])["input_ids"]) for r in build_records(docs, s))
        print(f"Token audit {s}: max={n}, limit={model.max_seq_length}")
else:
    print("sentence-transformers not installed: embedding runs skipped.")

log = [["backend", "strategy", "split", "query", "rank", "chunk_id", "start", "end", "score", "relevant", "text"]]
for backend in backends:
    for strategy in STRATEGIES:
        t = time.perf_counter()
        records = build_records(docs, strategy)
        engine = Retriever(records, backend)
        build = time.perf_counter() - t
        for split in ["dev", "test", "unanswerable"]:
            rankings, relevant, t = [], [], time.perf_counter()
            results = [(q, engine.search(q["query"])) for q in queries if q["split"] == split]
            seconds = time.perf_counter() - t
            for q, hits in results:
                good = {r["id"] for r in records if r["doc"] == q["doc"] and q["evidence"] in r["text"]}
                rankings.append([r["id"] for r, _ in hits])
                relevant.append(good)
                for rank, (r, s) in enumerate(hits, 1):
                    log.append([backend, strategy, split, q["query"], rank, r["id"], r["start"],
                                r["end"], f"{s:.3f}", r["id"] in good, r["text"]])
            if split != "unanswerable":
                hit, mrr = retrieval_metrics(rankings, relevant)
                print(f"{backend:9} {strategy:10} {split:4} chunks={len(records)} Hit@3={hit:.3f} "
                      f"MRR@3={mrr:.3f} index={build:.4f}s search={seconds:.4f}s")
                for q, ids, good in zip([q for q, _ in results], rankings, relevant):
                    if not good & set(ids):
                        print(f"    MISS: {q['query']} -> got {ids}")

with open("retrieval_log.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(log)
