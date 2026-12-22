# Provided data only: the fictional worked river written for this course.
# Each setting: (lures_blocked, lures_delivered, wanted_blocked, wanted_delivered)
settings = {
    "cautious":   (98, 2, 15, 85),
    "balanced":   (92, 8, 3, 97),
    "permissive": (70, 30, 1, 99),
}
COST_FN, COST_FP = 50, 20  # declared teaching figures, not measurements

for name, (tp, fn, fp, tn) in settings.items():
    assert tp + fn == 100 and fp + tn == 100, name  # same river every time
    bill = fn * COST_FN + fp * COST_FP
    print(name, "| correct:", tp + tn, "of 200 | error bill:", bill)

balanced = settings["balanced"]
print("Balanced accuracy:", (balanced[0] + balanced[3]) / 200)

# Base-rate river (W7): 10,000 messages, 10 of them spam.
spam, wanted = 10, 9990
caught = 9
wrongly_blocked = round(0.01 * wanted)
print("Blocked pile:", caught + wrongly_blocked,
      "| of which wanted:", wrongly_blocked)
