# Provided data only: eight fictional alerts from a fictional firm's
# queue, written for this course. Severity is a score from 1 to 5;
# confidence is low, medium, or high. Read-only counting.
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

high_severity = [a for a in alerts if a[2] >= 4]
high_confidence = [a for a in alerts if a[3] == "high"]
both = [a for a in alerts if a[2] >= 4 and a[3] == "high"]
check_first = [a for a in alerts if a[2] >= 4 and a[3] != "high"]
print("Total alerts:", len(alerts))
print("High severity:", len(high_severity))
print("High confidence:", len(high_confidence))
print("Both high:", len(both), "| first:", [a[0] for a in both])
print("High severity without high confidence:", len(check_first))
