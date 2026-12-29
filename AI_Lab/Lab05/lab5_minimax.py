import math
leaf_count = 0

def search(depth, index, max_turn, scores, target, prune, alpha=-math.inf, beta=math.inf):
    global leaf_count
    if depth == target:
        leaf_count += 1
        return scores[index]
    value = -math.inf if max_turn else math.inf
    for i in range(2):
        child = search(depth + 1, index * 2 + i, not max_turn, scores, target, prune, alpha, beta)
        if max_turn:
            value = max(value, child)
            alpha = max(alpha, value)
        else:
            value = min(value, child)
            beta = min(beta, value)
        if prune and alpha >= beta:
            break
    return value

def run(label, scores):
    global leaf_count
    depth = math.ceil(math.log2(len(scores)))
    scores = scores + [0] * (2 ** depth - len(scores))
    for name, prune in [("Minimax", False), ("Alpha-Beta", True)]:
        leaf_count = 0
        value = search(0, 0, True, scores, depth, prune)
        print(f"{label:22} {name:11} leaves={scores} value={value} evaluated={leaf_count}")

run("Tree 5.1 (padded)", [3, 5, 2, 9, 0, 7])
run("Tree 5.2", [3, 5, 2, 9, 3, 5, 2, 9])
run("5.2 good ordering", [5, 3, 9, 2, 5, 3, 9, 2])
run("5.2 other ordering", [9, 2, 5, 3, 9, 2, 5, 3])
