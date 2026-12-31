CAPS = {"judgement": 10, "implementation": 10, "honesty": 10, "communication": 10}
SPLIT = {"detector": 24, "playbook": 16}
assert sum(CAPS.values()) == 40 and sum(SPLIT.values()) == 40

def tally(scores):
    assert set(scores) == set(CAPS), "score all four lenses"
    for k, v in scores.items():
        assert 0 <= v <= CAPS[k], f"{k} out of range"
    total = sum(scores.values())
    if total >= 36:
        band = "course complete, ready for the intermediate level"
    elif total >= 28:
        band = "fix the named gaps, then proceed"
    else:
        band = "rework the module tutorials and file again"
    return total, band

key = {"attack_days": 5, "no_attack_days": 37}
assert sum(key.values()) == 42
specimen = {"judgement": 3, "implementation": 6, "honesty": 1, "communication": 4}
perfect = {"judgement": 10, "implementation": 10, "honesty": 10, "communication": 10}
mixed = {"judgement": 7, "implementation": 8, "honesty": 9, "communication": 7}
print("key:", key)
print("specimen:", tally(specimen))
print("perfect:", tally(perfect))
print("mixed:", tally(mixed))
