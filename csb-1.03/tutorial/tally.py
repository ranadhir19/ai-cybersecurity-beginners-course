MESSAGES = [f"M{i}" for i in range(1, 11)]
KEY = {"M1": "phishing", "M2": "phishing", "M3": "phishing", "M4": "no attack",
       "M5": "phishing", "M6": "no attack", "M7": "phishing", "M8": "no attack",
       "M9": "phishing", "M10": "phishing"}
print("Keyed phishing:", sum(v == "phishing" for v in KEY.values()),
      "| keyed no attack:", sum(v == "no attack" for v in KEY.values()))

def tally(scores):
    assert set(scores) == set(MESSAGES), "score all ten messages"
    for m, s in scores.items():
        assert set(s) == {"verdict", "tell", "verification"}, m
        assert all(v in (0, 1) for v in s.values()), m
    columns = {c: sum(s[c] for s in scores.values())
               for c in ("verdict", "tell", "verification")}
    total = sum(columns.values())
    if total >= 27:
        band = "ready — file the sheet with your red-flag checklist"
    elif total >= 20:
        band = "reread the key for the missed messages; judge those again in a week"
    else:
        band = "rewatch Parts 1 to 3, then retake the ten"
    return columns, total, band

perfect = {m: {"verdict": 1, "tell": 1, "verification": 1} for m in MESSAGES}
mixed = {m: {"verdict": 1, "tell": 1, "verification": 1} for m in MESSAGES}
for m in ("M4", "M6", "M8"):  # condemned all three honest messages
    mixed[m]["verdict"] = 0
for m in ("M5", "M10"):  # felt-based tells, not cited
    mixed[m]["tell"] = 0
for m in ("M1", "M9", "M3", "M7"):  # verified via the message's own channel
    mixed[m]["verification"] = 0
print("perfect:", tally(perfect))
print("mixed:", tally(mixed))
