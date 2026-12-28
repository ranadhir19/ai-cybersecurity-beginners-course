playbook = [
    ("Accounts", "CSB 1.02 Part 4", "written"),
    ("Data rules", "CSB 3.01 Part 4", "written"),
    ("Verification protocol", "CSB 1.04 Part 4", "written"),
    ("Incident hour", "CSB 3.04 Part 1", "written"),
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
counts = Counter(freq for _, freq in rhythm)
print("playbook sections:", len(playbook))
print("sections written:", sum(1 for s in playbook if s[2] == "written"))
print("rhythm habits:", len(rhythm))
print("weekly:", counts["weekly"], "monthly:", counts["monthly"],
      "quarterly:", counts["quarterly"])
print("quarterly habits:", [h for h, f in rhythm if f == "quarterly"])
