timeline = [
    ("contain", ["change the password from a clean route", "end other sessions"]),
    ("preserve", ["save the message", "screenshot the wrong address", "note the times"]),
    ("report", ["call the number on the bank card", "say what was entered and when"]),
    ("recover", ["new passkey", "check recovery codes", "review accounts",
                 "write the lesson back into the playbook"]),
]
sections = [
    ("Accounts", "CSB 1.02 Part 4"),
    ("Data rules", "CSB 3.01 Part 4"),
    ("Verification protocol", "CSB 1.04 Part 4"),
    ("Incident hour", "CSB 3.04 Part 1"),
]
rhythm = [
    ("Install updates", "weekly"),
    ("Test a restore", "monthly"),
    ("Review accounts", "quarterly"),
    ("Rehearse the incident hour", "quarterly"),
    ("Check recovery codes are reachable", "quarterly"),
    ("Review public recordings and posts", "quarterly"),
]
from collections import Counter
order = [verb for verb, _ in timeline]
print("incident hour order:", order)
print("order is the fixed order:",
      order == ["contain", "preserve", "report", "recover"])
print("actions pinned:", {verb: len(actions) for verb, actions in timeline})
print("playbook sections:", len(sections),
      [f"{name} from {src}" for name, src in sections])
counts = Counter(freq for _, freq in rhythm)
print("rhythm habits:", len(rhythm),
      "weekly:", counts["weekly"], "monthly:", counts["monthly"],
      "quarterly:", counts["quarterly"])
