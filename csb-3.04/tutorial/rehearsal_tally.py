"""CSB 3.04 Part 4 — Incident-hour rehearsal verification and self-scoring tally."""

FIXED_ORDER = ["contain", "preserve", "report", "recover"]

REHEARSAL = [
    ("contain", [
        "lock the card in the banking app already held",
        "change the email password through the real app already held",
        "end other sessions",
    ]),
    ("preserve", [
        "save the message",
        "screenshot the wrong address",
        "note the times",
        "keep the payment confirmation",
    ]),
    ("report", [
        "bank - the number on the card",
        "email provider - the published route on the playbook page",
    ]),
    ("recover", [
        "new passkey enrolled where offered",
        "recovery codes checked",
        "card statements watched",
        "missed verification check written back into the playbook",
    ]),
]

PLAYBOOK_SECTIONS = [
    ("Accounts", "CSB 1.02 Part 4"),
    ("Data rules", "CSB 3.01 Part 4"),
    ("Verification protocol", "CSB 1.04 Part 4"),
    ("Incident hour", "CSB 3.04 Part 1"),
]

RHYTHM_EVIDENCE = [
    "restore log (Part 3)",
    "review checklist (Part 3)",
]

order = [verb for verb, _ in REHEARSAL]
preserved = dict(REHEARSAL)["preserve"]
routes = dict(REHEARSAL)["report"]

print("incident hour order:", order)
print("order is the fixed order:", order == FIXED_ORDER)
print("actions per verb:", {verb: len(actions) for verb, actions in REHEARSAL})
print("items preserved before cleanup:", len(preserved), preserved)
print("report routes named:", len(routes), routes)
print("playbook sections used:", len(PLAYBOOK_SECTIONS),
      [f"{name} from {src}" for name, src in PLAYBOOK_SECTIONS])
print("rhythm evidence filed:", len(RHYTHM_EVIDENCE), RHYTHM_EVIDENCE)


def score(order_mark, preservation_mark, routes_mark, playbook_mark):
    total = order_mark + preservation_mark + routes_mark + playbook_mark
    if total >= 8:
        band = "ready"
    elif total >= 5:
        band = "fix-the-gaps"
    else:
        band = "rewatch"
    return (order_mark, preservation_mark, routes_mark, playbook_mark, total, band)


print("nadia:", score(1, 0, 0, 1))
print("model:", score(3, 3, 2, 2))
print("mixed:", score(2, 2, 1, 1))
