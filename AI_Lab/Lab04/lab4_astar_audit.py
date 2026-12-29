import heapq
graph = {"S": [("A", 1), ("B", 4)], "A": [("C", 2)], "B": [("G", 5)], "C": [("G", 3)], "G": []}
h = {"S": 5, "A": 4, "B": 4, "C": 2, "G": 0}
true_cost = {"S": 6, "A": 5, "B": 5, "C": 3, "G": 0}

def search(heuristic, title):
    print("\n" + title)
    frontier, best, expanded = [(heuristic["S"], 0, "S", ["S"])], {"S": 0}, []
    while frontier:
        f, g, node, path = heapq.heappop(frontier)
        if g != best[node]:
            continue
        if node == "G":
            print(f"goal G: g={g}  path={path}  expanded={expanded} count={len(expanded)}")
            return
        expanded.append(node)
        for nxt, w in graph[node]:
            if g + w < best.get(nxt, float("inf")):
                best[nxt] = g + w
                heapq.heappush(frontier, (g + w + heuristic[nxt], g + w, nxt, path + [nxt]))
        left = [f"{n}(g={a},h={heuristic[n]},f={t})" for t, a, n, _ in sorted(frontier)]
        print(f"expand {node}: g={g} h={heuristic[node]} f={f} | frontier: {left}")

for u in graph:
    print(f"admissible {u}: h={h[u]} <= true={true_cost[u]} -> {h[u] <= true_cost[u]}")
for u, edges in graph.items():
    for v, w in edges:
        print(f"consistent {u}->{v}: {h[u]} <= {w}+{h[v]} -> {h[u] <= w + h[v]}")
search(h, "A* with supplied heuristic")
search({n: 0 for n in graph}, "UCS control (h = 0)")
search({**h, "C": 10}, "A* with overestimate h(C)=10 (true cost 3)")
