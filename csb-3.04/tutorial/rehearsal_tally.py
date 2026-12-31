"""CSB 3.04 Part 4 rehearsal tally.

Provided-data listing for the incident-hour rehearsal: the fixed order,
the items the model rehearsal preserves, the report routes it names,
the playbook sections it uses, the rhythm evidence it files, and the
self-scoring tally (Planning section 14 marking for CSB 3.04:
order correct 3, preservation before cleanup 3, report routes named 2,
playbook complete 2 = 10).
"""

INCIDENT_HOUR = [
    ("contain", ["lock the card in the banking app already held",
                 "change the email password from a clean route",
                 "end the other sessions"]),
    ("preserve", ["save the message", "screenshot the wrong address",
                  "note the times", "keep the payment confirmation"]),
    ("report", ["bank - the number on the card",
                "email provider - the published route on the playbook page"]),
    ("recover", ["new passkey enrolled", "recovery codes checked",
                 "statements watched", "lesson written back into the playbook"]),
]
PLAYBOOK_SECTIONS = [
    ("Accounts", "CSB 1.02 Part 4"),
    ("Data rules", "CSB 3.01 Part 4"),
    ("Verification protocol", "CSB 1.04 Part 4"),
    ("Incident hour", "CSB 3.04 Part 1"),
]
RHYTHM_EVIDENCE = ["restore log (Part 3)", "review checklist (Part 3)"]


def score(order, preservation, routes, playbook):
    total = order + preservation + routes + playbook
    if total >= 8:
        band = "ready"
    elif total >= 5:
        band = "fix-the-gaps"
    else:
        band = "rewatch"
    return (order, preservation, routes, playbook, total, band)


order = [verb for verb, _ in INCIDENT_HOUR]
print("incident hour order:", order)
print("order is the fixed order:",
      order == ["contain", "preserve", "report", "recover"])
print("actions per verb:", {verb: len(actions) for verb, actions in INCIDENT_HOUR})
preserve_items = dict(INCIDENT_HOUR)["preserve"]
print("items preserved before cleanup:", len(preserve_items), preserve_items)
report_routes = dict(INCIDENT_HOUR)["report"]
print("report routes named:", len(report_routes), report_routes)
print("playbook sections used:", len(PLAYBOOK_SECTIONS),
      [f"{name} from {src}" for name, src in PLAYBOOK_SECTIONS])
print("rhythm evidence filed:", len(RHYTHM_EVIDENCE), RHYTHM_EVIDENCE)
print("nadia:", score(1, 0, 0, 1))
print("model:", score(3, 3, 2, 2))
print("mixed:", score(2, 2, 1, 1))
