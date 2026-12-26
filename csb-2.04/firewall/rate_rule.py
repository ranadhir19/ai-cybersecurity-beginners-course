# Run after the engine listing, in the same session. Provided data
# only: Mix A is the twelve fictional one-minute windows from Parts
# 1-2, exactly as tabled there; Mix B is a second fictional hour
# from the same simulator, new in this session. The detection rule:
# more than 10 knocks in a minute flags the minute. The truth table
# is the lab's answer key -- provided data can carry one; real
# traffic never does. The declared teaching price: checking one
# flag properly takes 5 analyst-minutes.
mix_a = [
    ("M01", 3), ("M02", 2), ("M03", 4), ("M04", 3),
    ("M05", 2), ("M06", 27), ("M07", 3), ("M08", 2),
    ("M09", 4), ("M10", 3), ("M11", 19), ("M12", 3),
]
mix_b = [
    ("B01", 4), ("B02", 3), ("B03", 5), ("B04", 4),
    ("B05", 18), ("B06", 4), ("B07", 3), ("B08", 5),
    ("B09", 12), ("B10", 4), ("B11", 3), ("B12", 4),
]
truth = {
    "M06": "attack", "M11": "benign update burst",
    "B05": "attack", "B09": "benign delivery-day burst",
}

def run(mix, name):
    flagged = [w for w in mix if w[1] > 10]
    print(name, "total knocks:", sum(w[1] for w in mix))
    print(name, "flagged:", flagged)
    return flagged

fa = run(mix_a, "Mix A")
fb = run(mix_b, "Mix B")
allf = fa + fb
false_alarms = [w for w in allf if truth[w[0]].startswith("benign")]
true_flags = [w for w in allf if truth[w[0]] == "attack"]
print("All flags:", len(allf), "| true flags:", len(true_flags),
      "| false alarms:", len(false_alarms))
print("False alarms:", false_alarms)
print("Checking all flags costs:", len(allf) * 5, "analyst-minutes")
print("False-alarm cost:", len(false_alarms) * 5, "analyst-minutes")
