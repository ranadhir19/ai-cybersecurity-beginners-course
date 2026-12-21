def tally(scores):
    assert set(scores) == {"verdict", "reasoning", "verification"}
    assert all(0 <= scores[k] <= 12 for k in scores)
    total = sum(scores.values())
    if total >= 33:
        band = "ready for Module 2"
    elif total >= 27:
        band = "fix the named gaps, then proceed"
    else:
        band = "rework the module tutorials and file again"
    return total, band

key = {"attack": 9, "no_attack": 3}
assert sum(key.values()) == 12
perfect = {"verdict": 12, "reasoning": 12, "verification": 12}
mixed = {"verdict": 10, "reasoning": 9, "verification": 11}
print("key:", key)
print("perfect:", tally(perfect))
print("mixed:", tally(mixed))
