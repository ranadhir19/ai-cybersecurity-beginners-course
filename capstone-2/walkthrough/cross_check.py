brief_key = {
    "T1": ("spam", "spam", 7.67), "T2": ("spam", "spam", 6.39),
    "T3": ("spam", "spam", 4.99), "T4": ("spam", "spam", 4.99),
    "T5": ("spam", "spam", 6.88), "T6": ("spam", "wanted", -5.15),
    "T7": ("wanted", "wanted", -6.70), "T8": ("wanted", "wanted", -1.62),
    "T9": ("wanted", "wanted", -1.03), "T10": ("wanted", "wanted", -5.69),
    "T11": ("wanted", "wanted", -4.84), "T12": ("wanted", "spam", 3.05),
}
walkthrough_key = {
    "T1": ("spam", "spam", 7.67), "T2": ("spam", "spam", 6.39),
    "T3": ("spam", "spam", 4.99), "T4": ("spam", "spam", 4.99),
    "T5": ("spam", "spam", 6.88), "T6": ("spam", "wanted", -5.15),
    "T7": ("wanted", "wanted", -6.70), "T8": ("wanted", "wanted", -1.62),
    "T9": ("wanted", "wanted", -1.03), "T10": ("wanted", "wanted", -5.69),
    "T11": ("wanted", "wanted", -4.84), "T12": ("wanted", "spam", 3.05),
}
matches = sum(1 for k in brief_key if brief_key[k] == walkthrough_key[k])
assert matches == 12, matches
tp = sum(1 for t, p, m in walkthrough_key.values() if t == "spam" and p == "spam")
fn = sum(1 for t, p, m in walkthrough_key.values() if t == "spam" and p == "wanted")
fp = sum(1 for t, p, m in walkthrough_key.values() if t == "wanted" and p == "spam")
tn = sum(1 for t, p, m in walkthrough_key.values() if t == "wanted" and p == "wanted")
print("key cross-check:", matches, "of 12 rows match the Brief key")
print("blocked spam:", tp, "| delivered spam:", fn,
      "| blocked wanted:", fp, "| delivered wanted:", tn)
print("held-out accuracy:", (tp + tn) / 12)
print("lure catch rate:", tp / (tp + fn))
print("error bill:", fn * 60 + fp * 15, "units (60 per delivered lure, 15 per eaten wanted)")
print("traps:", [k for k, (t, p, m) in walkthrough_key.items() if t != p])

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

specimen = {"judgement": 3, "implementation": 7, "honesty": 2, "communication": 5}
model = {"judgement": 10, "implementation": 10, "honesty": 10, "communication": 10}
print("specimen:", tally(specimen))
print("model:", tally(model))
