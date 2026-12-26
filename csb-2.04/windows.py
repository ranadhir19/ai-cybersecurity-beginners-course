# Provided data only: twelve fictional one-minute windows from the
# course firewall simulator, written for this course. Each number is
# the count of doors knocked (connection attempts) in that minute.
# Read-only counting. The detection rule: more than 10 knocks in a
# minute flags the minute.
windows = [
    ("M01", 3), ("M02", 2), ("M03", 4), ("M04", 3),
    ("M05", 2), ("M06", 27), ("M07", 3), ("M08", 2),
    ("M09", 4), ("M10", 3), ("M11", 19), ("M12", 3),
]

flagged = [w for w in windows if w[1] > 10]
quiet = [w for w in windows if w[1] <= 10]
print("Total windows:", len(windows))
print("Total knocks:", sum(w[1] for w in windows))
print("Quiet windows:", len(quiet), "| quiet knocks:", sum(w[1] for w in quiet))
print("Flagged windows:", len(flagged), "| first:", [w[0] for w in flagged])
print("Knocks inside flagged windows:", sum(w[1] for w in flagged))
