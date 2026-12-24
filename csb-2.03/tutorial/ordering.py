alerts = [
    ("R01", "identity sensor", 5, "high"),
    ("R02", "email gateway",   4, "high"),
    ("R03", "server sensor",   5, "high"),
    ("R04", "server sensor",   5, "medium"),
    ("R05", "endpoint sensor", 4, "low"),
    ("R06", "identity sensor", 4, "medium"),
    ("R07", "network sensor",  3, "high"),
    ("R08", "email gateway",   2, "high"),
    ("R09", "endpoint sensor", 3, "medium"),
    ("R10", "email gateway",   2, "low"),
    ("R11", "identity sensor", 3, "low"),
    ("R12", "email gateway",   1, "low"),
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
ordered = sorted(alerts, key=lambda a: (RANK[quadrant(a)], -a[2], -CONF[a[3]], a[0]))
for name in ("act now", "check first", "routine work", "watch or batch"):
    print(name + ":", sum(1 for a in alerts if quadrant(a) == name))
print("order:", [a[0] for a in ordered])

notes = {
    "R01": "ACT: freeze the bursar account's sessions and call the bursar on the held number, in parallel",
    "R03": "ACT: close the records file's permission back to its named group and preserve the access log",
    "R02": "ACT: pull the message from all 22 inboxes; ask via a channel the message did not supply whether its link was used",
    "R04": "CHECK: settle whether the outside address is a newly arranged backup service -- one records check",
    "R06": "CHECK: confirm the travel notice with the principal's office, on a channel the analyst chooses",
    "R05": "CHECK: wait for a second flag or a second witness before treating one flag as a verdict",
    "R07": "ROUTINE: confirm the scan's written schedule covers today, then close with that reason recorded",
    "R08": "ROUTINE: confirm the newsletter against the college's own campaign record, then close with that reason recorded",
    "R09": "WATCH: promote if the disk process is still running at the next check or the owner cannot confirm the copy",
    "R11": "WATCH: promote on any successful sign-in, or when the clerk is reached and denies the attempts",
    "R10": "BATCH: hold with R12 as one ticket; promote if a link mismatch or a second recipient report appears",
    "R12": "MERGED INTO R10: a second rule's flag on the same message -- one knock, one ticket",
}
for a in ordered:
    print(a[0], "|", quadrant(a), "|", notes[a[0]])
print("annotated:", len(notes), "of", len(alerts))
