# Provided data only: Part 1's eight fictional alerts, exactly as
# tabled there. Severity is a score from 1 to 5; confidence is
# low, medium, or high. Read-only quadrant placement.
alerts = [
    ("A1", "identity sensor",       5, "high"),
    ("A2", "endpoint sensor",       4, "high"),
    ("A3", "email gateway",         2, "low"),
    ("A4", "network sensor",        3, "medium"),
    ("A5", "identity sensor",       4, "low"),
    ("A6", "server sensor",         5, "medium"),
    ("A7", "email gateway",         1, "low"),
    ("A8", "endpoint sensor",       3, "high"),
]

def quadrant(severity, confidence):
    high_severity = severity >= 4
    high_confidence = confidence == "high"
    if high_severity and high_confidence:
        return "act now"
    if high_severity:
        return "check first"
    if high_confidence:
        return "routine work"
    return "watch or batch"

placed = [(a[0], quadrant(a[2], a[3])) for a in alerts]
for alert_id, box in placed:
    print(alert_id, "->", box)
for box in ("act now", "check first", "routine work", "watch or batch"):
    print(box + ":", sum(1 for _, b in placed if b == box))
print("Bramble alert 2417 ->", quadrant(5, "medium"))
