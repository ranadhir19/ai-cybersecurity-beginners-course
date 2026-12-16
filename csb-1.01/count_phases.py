import csv
from collections import Counter

# Provided data only: the fictional week-at-two-desks table (see week-at-two-desks.csv).
with open("week-at-two-desks.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

counts = Counter(row["Phase"] for row in rows)
for phase, n in counts.items():
    print(phase, n)
print("Total events logged:", len(rows))
