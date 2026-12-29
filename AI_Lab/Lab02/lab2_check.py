from lab2_model import MemoryAgent

agent = MemoryAgent()
assert agent.step(29, True) == ("COOL", True)
assert agent.step(29, True) == ("COOL", False)
assert agent.step(26, True) == ("IDLE", True)
assert agent.step(20, True) == ("IDLE", False)
assert agent.step(35, False) == ("ECO", True)
print("All 5 checks passed")
