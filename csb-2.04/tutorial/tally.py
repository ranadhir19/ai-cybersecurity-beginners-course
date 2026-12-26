CAPS = {"verdict": 8, "settling": 4}
def tally(scores):
    assert set(scores) == set(CAPS), "score both criteria"
    for k, v in scores.items():
        assert 0 <= v <= CAPS[k], f"{k} out of range"
    total = sum(scores.values())
    if total >= 10:
        band = "ready — file it with your Part 3 detector"
    elif total >= 6:
        band = "fix the gaps, then file it"
    else:
        band = "rewatch the parts the missing marks came from, then judge four fresh anomalies again"
    return total, band
specimen = {"verdict": 2, "settling": 2}
model = {"verdict": 8, "settling": 4}
mixed = {"verdict": 6, "settling": 3}
print("specimen:", tally(specimen))
print("model:", tally(model))
print("mixed:", tally(mixed))
