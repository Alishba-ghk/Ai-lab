# Synthetic lab assumptions: these limits are not a real scholarship policy.
def screen(score, documents_complete, attendance, fee_cleared):
    if not documents_complete:
        return "Hold", "documents are missing"
    if score < 70:
        return "Hold", "score is below 70"
    if attendance < 75:
        return "Hold", "attendance is below 75%"
    if not fee_cleared:
        return "Hold", "fee is not cleared"
    return "Review", "all four conditions passed"

tests = [  # input, expected
    ((85, True, 90, True), "Review"),   # everything passes
    ((85, True, 60, True), "Hold"),     # only attendance fails
    ((85, True, 90, False), "Hold"),    # only fee fails
    ((70, True, 75, True), "Review"),   # exact boundaries
]
for data, expected in tests:
    actual, reason = screen(*data)
    print(f"input={data} expected={expected} actual={actual} reason={reason}")
    assert actual == expected
