# Provided data only: six monthly audits of one fictional behaviour detector,
# each month 200 hand-labelled programs (100 malicious, 100 benign) plus a
# fixed 40-program golden set rescored monthly. Written for this course.
months = [
    # month, caught, missed, blocked benign, golden correct (of 40),
    # rows with any flag recorded (of 200), misses using the slow-start pattern
    ("Jan", 92,  8, 6, 38, 156,  1),
    ("Feb", 90, 10, 6, 38, 155,  3),
    ("Mar", 86, 14, 7, 38, 157,  8),
    ("Apr", 81, 19, 7, 38, 154, 15),
    ("May", 44, 56, 7, 28,  82, 12),
    ("Jun", 45, 55, 8, 28,  84, 13),
]
for name, tp, fn, fp, golden, flagged, slow in months:
    tn = 100 - fp
    acc = (tp + tn) / 200 * 100
    print(name, "| accuracy", acc, "| missed", fn, "| blocked benign", fp,
          "| golden", golden / 40 * 100, "| rows with any flag", flagged / 200 * 100,
          "| slow-start misses", slow, "of", fn)
accs = [(tp + 100 - fp) / 2 for _, tp, fn, fp, *_ in months]
print("Jan-Apr slide:", accs[0], "->", accs[3], "| Apr->May step:", accs[3] - accs[4])
print("May misses not slow-start:", months[4][2] - months[4][6])
