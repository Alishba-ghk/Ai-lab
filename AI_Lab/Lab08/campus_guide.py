"""Student Campus Guide: tokenize -> keyword rule -> BFS route -> short response."""
import string
from collections import deque

SERVICES = {   # service: (keywords, response)
    "Library": ("library book borrow", "The library handles borrowing and study rooms."),
    "Registration": ("registration register enrollment", "Registration handles course enrollment."),
    "Accounts": ("fee payment challan accounts", "Accounts handles fee questions."),
    "Medical Room": ("sick medical doctor injury", "Go to the medical room. In an emergency call for help."),
    "Exam Office": ("exam result transcript recheck", "The exam office handles results."),
}
MAP = {"Helpdesk": ["Block A", "Block B"], "Block A": ["Library", "Registration"],
       "Block B": ["Accounts", "Cafeteria"], "Cafeteria": ["Medical Room"],
       "Registration": ["Exam Office"], "Library": [], "Accounts": [],
       "Medical Room": [], "Exam Office": []}

def clean(text):
    return text.lower().translate(str.maketrans("", "", string.punctuation)).split()

def find_service(words):
    for service, (keywords, _) in SERVICES.items():
        if set(words) & set(keywords.split()):
            return service
    return None

def route(goal, start="Helpdesk"):
    queue, parent = deque([start]), {start: None}
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for nxt in MAP[node]:
            if nxt not in parent:
                parent[nxt] = node
                queue.append(nxt)

def guide(query):
    service = find_service(clean(query))
    if not service:
        return "I did not understand. Try words like library, fee, exam, registration or medical."
    return f"Service: {service}\nRoute: {' -> '.join(route(service))}\n{SERVICES[service][1]}"

if __name__ == "__main__":
    while True:
        try:
            q = input("Ask (or exit): ")
        except EOFError:
            break
        if q.lower() == "exit":
            break
        print(guide(q))
