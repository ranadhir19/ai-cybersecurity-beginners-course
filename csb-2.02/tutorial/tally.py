CAPS = {"diagnosis": 4, "prescription": 3, "evidence": 3}

def tally(scores):
    assert set(scores) == set(CAPS), "score all three criteria"
    for k, v in scores.items():
        assert 0 <= v <= CAPS[k], f"{k} out of range"
    total = sum(scores.values())
    if total >= 9:
        band = "ready — file it with your Part 3 verdict table"
    elif total >= 5:
        band = "fix the gaps, then file it"
    else:
        band = "rewatch the parts the missing marks came from, then rewrite"
    return total, band

specimen = {"diagnosis": 1, "prescription": 1, "evidence": 0}
model = {"diagnosis": 4, "prescription": 3, "evidence": 3}
mixed = {"diagnosis": 4, "prescription": 1, "evidence": 1}
print("specimen:", tally(specimen))
print("model:", tally(model))
print("mixed:", tally(mixed))
