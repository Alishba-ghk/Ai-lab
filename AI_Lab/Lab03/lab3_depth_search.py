graph = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"], "D": [], "E": ["G"], "F": [], "G": []}

def dls(g, node, goal, limit, path=None):
    path = path or [node]
    if node == goal:
        return "FOUND", path
    if limit == 0:
        return ("CUTOFF" if any(n not in path for n in g[node]) else "FAILURE"), None
    cutoff = False
    for n in g[node]:
        if n in path:          # path-local cycle check
            continue
        status, found = dls(g, n, goal, limit - 1, path + [n])
        if status == "FOUND":
            return status, found
        cutoff = cutoff or status == "CUTOFF"
    return ("CUTOFF" if cutoff else "FAILURE"), None

def iddfs(g, start, goal, max_depth):
    tried = []
    for limit in range(max_depth + 1):
        tried.append(limit)
        status, path = dls(g, start, goal, limit)
        if status != "CUTOFF":
            break
    return status, path, tried

for limit in [1, 2, 3, 4]:
    print("DLS limit", limit, "->", dls(graph, "A", "G", limit))
for depth in [1, 2, 3, 4]:
    print("IDDFS max", depth, "-> status, path, limits:", iddfs(graph, "A", "G", depth))
print("Start = goal:", dls(graph, "A", "A", 0))
print("Unreachable:", iddfs(graph, "A", "Z", 5))
cycle = {"A": ["B"], "B": ["A", "C"], "C": []}
print("Cycle graph:", iddfs(cycle, "A", "C", 4))
