def tally(scores):
    assert set(scores) == {"code_word", "callback", "money_rule", "inventory"}
    assert scores["code_word"] in range(4) and scores["callback"] in range(4)
    assert scores["money_rule"] in range(3) and scores["inventory"] in range(3)
    total = sum(scores.values())
    if total >= 9:
        band = "ready - rehearse the callback once this week"
    elif total >= 6:
        band = "fix the named gaps, then file it"
    else:
        band = "rewatch Parts 1 to 3, then write it again"
    return total, band

specimen = {"code_word": 1, "callback": 1, "money_rule": 0, "inventory": 0}
model = {"code_word": 3, "callback": 3, "money_rule": 2, "inventory": 2}
mixed = {"code_word": 2, "callback": 3, "money_rule": 2, "inventory": 1}
print("specimen:", tally(specimen))
print("model:", tally(model))
print("mixed:", tally(mixed))
