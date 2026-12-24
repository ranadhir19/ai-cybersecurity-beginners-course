CAPS = {"order": 4, "actions": 3, "deferred": 3}
def tally(scores):
    assert set(scores) == set(CAPS), "score all three criteria"
    for k, v in scores.items():
        assert 0 <= v <= CAPS[k], f"{k} out of range"
    total = sum(scores.values())
    if total >= 9:
        band = "ready — file it with your Part 3 notes"
    elif total >= 5:
        band = "fix the gaps, then file it"
    else:
        band = "rewatch the parts the missing marks came from, then rewrite"
    return total, band
specimen = {"order": 1, "actions": 1, "deferred": 0}
model = {"order": 4, "actions": 3, "deferred": 3}
mixed = {"order": 3, "actions": 2, "deferred": 2}
print("specimen:", tally(specimen))
print("model:", tally(model))
print("mixed:", tally(mixed))
