CAPS = {"concrete": 4, "checker": 3, "route": 3}
def tally(scores):
    assert set(scores) == set(CAPS), "score all three criteria"
    for k, v in scores.items():
        assert 0 <= v <= CAPS[k], f"{k} out of range"
    total = sum(scores.values())
    if total >= 9:
        band = "ready - file the rules where you actually work"
    elif total >= 6:
        band = "fix the gaps the missing marks name"
    else:
        band = "rewatch the parts the missing marks came from, then write the page again"
    return total, band
specimen = {"concrete": 1, "checker": 0, "route": 1}
model = {"concrete": 4, "checker": 3, "route": 3}
mixed = {"concrete": 3, "checker": 3, "route": 1}
print("specimen:", tally(specimen))
print("model:", tally(model))
print("mixed:", tally(mixed))
