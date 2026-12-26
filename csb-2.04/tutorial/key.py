# Provided data only: the four fictional anomaly cards of section
# 3b and their keyed verdicts from section 3c, written for this
# course. Read-only counting. The declared teaching price:
# checking one flag properly takes 5 analyst-minutes.
key = [
    ("A1", "point and pattern", "attack"),
    ("A2", "context", "tuesday"),
    ("A3", "point", "unsettleable"),
    ("A4", "pattern", "attack"),
]
from collections import Counter
counts = Counter(v for _, _, v in key)
print("Anomalies:", len(key))
print("Attacks:", counts["attack"], "| Tuesdays:", counts["tuesday"],
      "| Unsettleable:", counts["unsettleable"])
print("Keyed verdicts:", [(a, v) for a, _, v in key])
print("Checking all flags costs:", len(key) * 5, "analyst-minutes")
print("Marks available:", len(key) * 2, "verdict +", len(key) * 1,
      "settling evidence =", len(key) * 3)
