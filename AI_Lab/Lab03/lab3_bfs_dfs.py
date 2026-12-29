from collections import deque
graph = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"], "D": [], "E": ["G"], "F": [], "G": []}

def bfs(start, goal):
    queue, seen, order = deque([(start, [start])]), {start}, []
    while queue:
        node, path = queue.popleft()
        order.append(node)
        if node == goal:
            print("  processed", node, "| queue:", [n for n, _ in queue])
            return path, order
        for n in graph[node]:
            if n not in seen:
                seen.add(n)
                queue.append((n, path + [n]))
        print("  processed", node, "| queue:", [n for n, _ in queue])
    return None, order

def dfs(start, goal):
    stack, seen, order = [(start, [start])], set(), []
    while stack:
        node, path = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        if node == goal:
            print("  processed", node, "| stack (top last):", [n for n, _ in stack])
            return path, order
        for n in reversed(graph[node]):   # reversed so first neighbour is popped first
            stack.append((n, path + [n]))
        print("  processed", node, "| stack (top last):", [n for n, _ in stack])
    return None, order

for name, search in [("BFS", bfs), ("DFS", dfs)]:
    print(name)
    path, order = search("A", "G")
    print(name, "path:", path, "| visit order:", order)
