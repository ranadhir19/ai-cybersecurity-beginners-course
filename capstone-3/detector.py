# Capstone 3 starter detector — plain Python, standard library only.
# Baseline period (tuning data): 14 days x 6 accounts = 84 account-days,
# verified clean. Its measured ranges, which set the thresholds below:
#   daily sign-ins per account-day: 2 to 7
#   unusual-hour sign-ins per account-day: 0 to 1
#   new devices per account-day: 0 to 1
# Sealed period (judged data): 7 days x 6 accounts = 42 account-days.
# Each row: (day, account, sign-ins, unusual-hour sign-ins, new devices).

heldout = [
    (1, "ana", 5, 0, 0), (1, "ben", 9, 0, 0), (1, "cara", 4, 0, 0),
    (1, "dev", 3, 0, 0), (1, "elena", 6, 1, 0), (1, "farid", 4, 0, 0),
    (2, "ana", 4, 0, 0), (2, "ben", 5, 0, 0), (2, "cara", 7, 3, 0),
    (2, "dev", 4, 0, 0), (2, "elena", 5, 0, 0), (2, "farid", 5, 0, 1),
    (3, "ana", 14, 4, 1), (3, "ben", 6, 0, 0), (3, "cara", 5, 0, 0),
    (3, "dev", 3, 1, 0), (3, "elena", 6, 0, 0), (3, "farid", 5, 0, 1),
    (4, "ana", 5, 0, 0), (4, "ben", 4, 0, 0), (4, "cara", 4, 0, 0),
    (4, "dev", 5, 0, 0), (4, "elena", 10, 0, 0), (4, "farid", 5, 0, 1),
    (5, "ana", 6, 0, 0), (5, "ben", 12, 3, 2), (5, "cara", 3, 0, 0),
    (5, "dev", 4, 0, 0), (5, "elena", 5, 1, 0), (5, "farid", 4, 0, 0),
    (6, "ana", 3, 0, 0), (6, "ben", 3, 0, 0), (6, "cara", 2, 0, 0),
    (6, "dev", 6, 1, 1), (6, "elena", 3, 0, 0), (6, "farid", 3, 0, 0),
    (7, "ana", 2, 0, 0), (7, "ben", 2, 0, 0), (7, "cara", 2, 0, 0),
    (7, "dev", 2, 0, 0), (7, "elena", 2, 0, 0), (7, "farid", 2, 0, 0),
]

# The grader's key lives in the scoring file only. It is reproduced in
# this pack's reference section for the grader; it is never shown in
# the Brief video and is published only with the Walkthrough.
KEY_ATTACK = {(3, "ana"), (5, "ben"),
              (2, "farid"), (3, "farid"), (4, "farid")}

REVIEW_MINUTES = 12  # declared teaching price per flagged day reviewed

def flag(row):
    day, account, signins, odd_hour, new_devices = row
    return signins >= 9 or odd_hour >= 2 or new_devices >= 2

tp = fp = fn = tn = 0
for row in heldout:
    flagged = flag(row)
    attack = (row[0], row[1]) in KEY_ATTACK
    print(f"day {row[0]} {row[1]:6s} sign-ins {row[2]:2d} odd-hour {row[3]} "
          f"new-devices {row[4]} | {'FLAG' if flagged else 'quiet'}")
    if flagged and attack: tp += 1
    elif flagged: fp += 1
    elif attack: fn += 1
    else: tn += 1

print("account-days:", len(heldout))
print("caught attacks:", tp, "| missed attacks:", fn,
      "| false alarms:", fp, "| quiet days correct:", tn)
print("held-out accuracy:", round((tp + tn) / len(heldout), 4))
print("attack catch rate:", tp / (tp + fn))
print("false-alarm bill:", fp * REVIEW_MINUTES,
      "analyst-minutes (12 per false alarm)")
