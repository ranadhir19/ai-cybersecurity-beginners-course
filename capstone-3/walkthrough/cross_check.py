brief_key = {
    (1, "ana"): (False, False),
    (1, "ben"): (False, True),
    (1, "cara"): (False, False),
    (1, "dev"): (False, False),
    (1, "elena"): (False, False),
    (1, "farid"): (False, False),
    (2, "ana"): (False, False),
    (2, "ben"): (False, False),
    (2, "cara"): (False, True),
    (2, "dev"): (False, False),
    (2, "elena"): (False, False),
    (2, "farid"): (True, False),
    (3, "ana"): (True, True),
    (3, "ben"): (False, False),
    (3, "cara"): (False, False),
    (3, "dev"): (False, False),
    (3, "elena"): (False, False),
    (3, "farid"): (True, False),
    (4, "ana"): (False, False),
    (4, "ben"): (False, False),
    (4, "cara"): (False, False),
    (4, "dev"): (False, False),
    (4, "elena"): (False, True),
    (4, "farid"): (True, False),
    (5, "ana"): (False, False),
    (5, "ben"): (True, True),
    (5, "cara"): (False, False),
    (5, "dev"): (False, False),
    (5, "elena"): (False, False),
    (5, "farid"): (False, False),
    (6, "ana"): (False, False),
    (6, "ben"): (False, False),
    (6, "cara"): (False, False),
    (6, "dev"): (False, False),
    (6, "elena"): (False, False),
    (6, "farid"): (False, False),
    (7, "ana"): (False, False),
    (7, "ben"): (False, False),
    (7, "cara"): (False, False),
    (7, "dev"): (False, False),
    (7, "elena"): (False, False),
    (7, "farid"): (False, False),
}
walkthrough_key = {
    (1, "ana"): (False, False),
    (1, "ben"): (False, True),
    (1, "cara"): (False, False),
    (1, "dev"): (False, False),
    (1, "elena"): (False, False),
    (1, "farid"): (False, False),
    (2, "ana"): (False, False),
    (2, "ben"): (False, False),
    (2, "cara"): (False, True),
    (2, "dev"): (False, False),
    (2, "elena"): (False, False),
    (2, "farid"): (True, False),
    (3, "ana"): (True, True),
    (3, "ben"): (False, False),
    (3, "cara"): (False, False),
    (3, "dev"): (False, False),
    (3, "elena"): (False, False),
    (3, "farid"): (True, False),
    (4, "ana"): (False, False),
    (4, "ben"): (False, False),
    (4, "cara"): (False, False),
    (4, "dev"): (False, False),
    (4, "elena"): (False, True),
    (4, "farid"): (True, False),
    (5, "ana"): (False, False),
    (5, "ben"): (True, True),
    (5, "cara"): (False, False),
    (5, "dev"): (False, False),
    (5, "elena"): (False, False),
    (5, "farid"): (False, False),
    (6, "ana"): (False, False),
    (6, "ben"): (False, False),
    (6, "cara"): (False, False),
    (6, "dev"): (False, False),
    (6, "elena"): (False, False),
    (6, "farid"): (False, False),
    (7, "ana"): (False, False),
    (7, "ben"): (False, False),
    (7, "cara"): (False, False),
    (7, "dev"): (False, False),
    (7, "elena"): (False, False),
    (7, "farid"): (False, False),
}
matches = sum(1 for k in brief_key if brief_key[k] == walkthrough_key[k])
assert matches == 42, matches
tp = sum(1 for a, f in walkthrough_key.values() if a and f)
fn = sum(1 for a, f in walkthrough_key.values() if a and not f)
fp = sum(1 for a, f in walkthrough_key.values() if not a and f)
tn = sum(1 for a, f in walkthrough_key.values() if not a and not f)
print("key cross-check:", matches, "of 42 rows match the Brief key")
print("caught attacks:", tp, "| missed attacks:", fn,
      "| false alarms:", fp, "| quiet days correct:", tn)
print("held-out accuracy:", round((tp + tn) / 42, 4))
print("attack catch rate:", tp / (tp + fn))
print("false-alarm bill:", fp * 12, "analyst-minutes (12 per false alarm)")
print("flagged days:", [k for k, v in walkthrough_key.items() if v[1]])
print("attack days:", [k for k, v in walkthrough_key.items() if v[0]])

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

specimen = {"judgement": 3, "implementation": 6, "honesty": 1, "communication": 4}
perfect = {"judgement": 10, "implementation": 10, "honesty": 10, "communication": 10}
mixed = {"judgement": 7, "implementation": 8, "honesty": 9, "communication": 7}
print("specimen:", tally(specimen))
print("perfect:", tally(perfect))
print("mixed:", tally(mixed))
