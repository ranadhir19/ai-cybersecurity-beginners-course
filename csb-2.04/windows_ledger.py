# Provided data only: Part 1's twelve fictional one-minute windows
# from the course firewall simulator, exactly as tabled there. Each
# number is the count of doors knocked (connection attempts) in
# that minute. Read-only counting. The detection rule: more than
# 10 knocks in a minute flags the minute. The declared teaching
# price: checking one flag properly takes 5 analyst-minutes.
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
print("Checking both flags costs:", len(flagged) * 5, "analyst-minutes")
print("Twenty false alarms cost:", 20 * 5, "analyst-minutes")
