CAPS = {"judgement": 10, "implementation": 10, "honesty": 10, "communication": 10}

def tally(scores):
    assert set(scores) == set(CAPS), "score all four lenses"
    for k, v in scores.items():
        assert 0 <= v <= CAPS[k], f"{k} out of range"
    total = sum(scores.values())
    if total >= 36:
        band = "ready for Module 3"
    elif total >= 28:
        band = "fix the named gaps, then proceed"
    else:
        band = "rework the module tutorials and file again"
    return total, band

key = {"spam": 6, "wanted": 6}
assert sum(key.values()) == 12
specimen = {"judgement": 3, "implementation": 7, "honesty": 2, "communication": 5}
model = {"judgement": 10, "implementation": 10, "honesty": 10, "communication": 10}
print("key:", key)
print("specimen:", tally(specimen))
print("model:", tally(model))
