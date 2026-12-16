import csv

# Provided exercise only: the learner's own self-marked verdict sheet.
with open("verdict-sheet.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

total = 0
for row in rows:
    phase = int(row["phase_mark"])
    capability = int(row["capability_mark"])
    defence = int(row["defence_mark"])
    assert phase in (0, 1), "phase_mark must be 0 or 1"
    assert capability in (0, 1), "capability_mark must be 0 or 1"
    assert defence in (0, 1, 2), "defence_mark must be 0, 1 or 2"
    total += phase + capability + defence

print("Cards marked:", len(rows))
print("Total:", total, "of", 4 * len(rows))
if total >= 20:
    print("Band: ready for the larger Capstone One pack")
elif total >= 14:
    print("Band: rewatch the named part, then re-mark")
else:
    print("Band: redo Parts 1 and 2 of this topic first")
