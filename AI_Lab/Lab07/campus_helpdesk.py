"""Campus Helpdesk Assistant (rule-based agent + BFS + keyword NLP).
PEAS  P: correct service, valid route, safe fallback | E: campus support map, student
      A: printed route and message | S: typed query
"""
import re
from collections import deque

campus = {"Helpdesk": ["Admin Block", "Student Center"],
          "Admin Block": ["Registration Office", "Accounts Office"],
          "Student Center": ["Library", "IT Lab"],
          "Registration Office": [], "Accounts Office": [], "Library": [], "IT Lab": []}

services = {
    "Registration Office": ({"registration", "register", "enroll", "course"}, "Bring your student card and course list."),
    "Accounts Office": ({"fee", "fees", "challan", "payment"}, "Keep your payment slip with you."),
    "Library": ({"library", "book", "books", "borrow"}, "Ask the desk about loan limits."),
    "IT Lab": ({"password", "wifi", "login", "computer"}, "Never share your password."),
}

def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def classify(tokens):
    scores = {name: len(words & set(tokens)) for name, (words, _) in services.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else None

def bfs(start, goal):
    queue, seen = deque([[start]]), {start}
    while queue:
        path = queue.popleft()
        if path[-1] == goal:
            return path
        for n in campus[path[-1]]:
            if n not in seen:
                seen.add(n)
                queue.append(path + [n])

def answer(query):
    tokens = tokenize(query)
    service = classify(tokens)
    if service is None:
        return f"Tokens: {tokens}\nSorry, I could not identify a service. Please visit the Helpdesk."
    return (f"Tokens: {tokens}\nService: {service}\nRoute: {' -> '.join(bfs('Helpdesk', service))}\n"
            f"Tip: {services[service][1]} (demo advice, not official)")

if __name__ == "__main__":
    while True:
        try:
            query = input("Query (or exit): ")
        except EOFError:
            break
        if query.lower() == "exit":
            break
        print(answer(query))
