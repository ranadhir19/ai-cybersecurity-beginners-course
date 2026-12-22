CAPS = {"A_trade": 2, "A_asymmetry": 2, "B_trade": 2, "B_asymmetry": 2,
        "C_trade": 2, "C_asymmetry": 2}

def tally(scores):
    assert set(scores) == set(CAPS), "score all six halves"
    for k, v in scores.items():
        assert 0 <= v <= CAPS[k], f"{k} out of range"
    total = sum(scores.values())
    if total >= 10:
        band = "ready — file it with your Part 3 error reading"
    elif total >= 6:
        band = "rewrite the weakest defence"
    else:
        band = "rewatch the part that price came from, then rewrite"
    return total, band

specimen = {"A_trade": 0, "A_asymmetry": 0, "B_trade": 0, "B_asymmetry": 1,
            "C_trade": 2, "C_asymmetry": 0}
model = {"A_trade": 2, "A_asymmetry": 2, "B_trade": 2, "B_asymmetry": 2,
         "C_trade": 2, "C_asymmetry": 2}
print("specimen:", tally(specimen))
print("model:", tally(model))
