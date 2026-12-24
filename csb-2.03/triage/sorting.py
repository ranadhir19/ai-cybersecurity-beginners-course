# Provided data only: twelve fictional alerts from a fictional firm,
# written for this course. Sorting and counting only; nothing here
# touches a real system.
alerts = [
    ("Q01", "identity sensor", 5, "high"),
    ("Q02", "server sensor",   5, "medium"),
    ("Q03", "email gateway",   4, "high"),
    ("Q04", "endpoint sensor", 4, "low"),
    ("Q05", "network sensor",  3, "high"),
    ("Q06", "identity sensor", 4, "medium"),
    ("Q07", "email gateway",   2, "low"),
    ("Q08", "endpoint sensor", 3, "medium"),
    ("Q09", "server sensor",   5, "high"),
    ("Q10", "network sensor",  2, "medium"),
    ("Q11", "identity sensor", 3, "low"),
    ("Q12", "email gateway",   1, "low"),
]
CONF = {"high": 3, "medium": 2, "low": 1}

def quadrant(a):
    if a[2] >= 4 and a[3] == "high":
        return "act now"
    if a[2] >= 4:
        return "check first"
    if a[3] == "high":
        return "routine work"
    return "watch or batch"

RANK = {"act now": 0, "check first": 1, "routine work": 2, "watch or batch": 3}
ordered = sorted(alerts,
                 key=lambda a: (RANK[quadrant(a)], -a[2], -CONF[a[3]], a[0]))
for name in ("act now", "check first", "routine work", "watch or batch"):
    print(name + ":", sum(1 for a in alerts if quadrant(a) == name))
print("order:", [a[0] for a in ordered])
