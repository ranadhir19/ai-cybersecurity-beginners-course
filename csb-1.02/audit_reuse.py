import csv
from collections import Counter

# Provided data only: the fictional reuse table (see pack CSB 1.02 Part 1 section 3b).
with open("reuse-table.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

choices = Counter(row["Password choice (label)"] for row in rows)
shared = {label: n for label, n in choices.items() if n > 1}
print("Accounts listed:", len(rows))
print("Password choices appearing more than once:", len(shared))
for label, n in shared.items():
    print("shared:", label, "x", n)
