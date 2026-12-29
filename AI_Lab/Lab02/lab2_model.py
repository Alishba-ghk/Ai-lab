from lab2_percepts import ClassroomAgent

class MemoryAgent(ClassroomAgent):
    """Remembers the last mode so the same command is not sent twice."""
    def __init__(self):
        self.last_mode = None

    def step(self, temp, occupied):
        target = self.act(temp, occupied)
        send = target != self.last_mode
        self.last_mode = target
        return target, send

if __name__ == "__main__":
    agent = MemoryAgent()
    percepts = [(29, True), (29, True), (26, True), (20, True), (19, True), (29, False),
                (26.1, True), (25.9, True), (26.1, True)]   # last three = noisy sensor
    print("previous | percept | target | command")
    for p in percepts:
        previous = agent.last_mode
        target, send = agent.step(*p)
        print(previous, p, target, "SEND" if send else "no command", sep=" | ")
