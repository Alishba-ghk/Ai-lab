import heapq
from collections import deque
# Weighted version of the graph. C -> G is an added corridor.
graph = {"A": {"B": 1, "C": 2}, "B": {"D": 2, "E": 1}, "C": {"F": 3, "G": 10},
         "D": {}, "E": {"G": 1}, "F": {}, "G": {}}

def ucs(start, goal):
    frontier, best, order = [(0, start, [start])], {start: 0}, []
    while frontier:
        cost, node, path = heapq.heappop(frontier)
        if cost > best[node]:
            continue
        order.append((node, cost))
        if node == goal:
            return path, cost, order
        for n, w in graph[node].items():
            if cost + w < best.get(n, float("inf")):
                best[n] = cost + w
                heapq.heappush(frontier, (cost + w, n, path + [n]))
    return None, None, order

def bfs(start, goal):
    queue, seen = deque([[start]]), {start}
    while queue:
        path = queue.popleft()
        if path[-1] == goal:
            return path
        for n in graph[path[-1]]:
            if n not in seen:
                seen.add(n)
                queue.append(path + [n])

def path_cost(path):
    return sum(graph[a][b] for a, b in zip(path, path[1:]))

path, cost, order = ucs("A", "G")
print("UCS processing order (node, cost):", order)
print("UCS path:", path, "cost:", cost, "| checked sum:", path_cost(path), "| edges:", len(path) - 1)
p = bfs("A", "G")
print("BFS path:", p, "cost:", path_cost(p), "| edges:", len(p) - 1)
