"""CSB 3.03 Part 4 — Pre-launch checklist and self-scoring tally."""
from collections import Counter

CHECKS = [
    ("K1", "F1", "critical", "code", "The code a visitor downloads",
     "Move the key server-side, into an environment variable"),
    ("K2", "F2", "critical", "repo", "The public repository, including earlier versions",
     "Revoke and rotate the key; keep it in an environment variable"),
    ("K3", "F3", "high", "code", "The server endpoint, per caller per hour",
     "Set a ceiling per caller per period, from real use"),
    ("K4", "F4", "high", "account-settings", "The provider account settings (not the code)",
     "Set a spend alert in account settings, at a line chosen in advance"),
    ("K5", "F5", "high", "code", "The server door, where callers arrive",
     "Name the accepted callers; refuse the rest before any model call"),
    ("K6", "F6", "medium", "log", "The startup log line",
     "Log that a key was loaded, metadata only; never any part of the key"),
    ("K7", "F7", "medium", "log", "The log's default record",
     "Log caller, outcome and prompt size in characters; never the full prompt"),
    ("K8", "F8", "low", "docs", "The project's launch notes",
     "Write the plan: revoke, issue a new key, assume every copy is hostile"),
]

# Against the as-found demo, all 8 checks fail.
as_found_passed = {c[0]: False for c in CHECKS}
failed = [c for c in CHECKS if not as_found_passed[c[0]]]
sev_counts = Counter(c[2] for c in failed)

print("checks run:", len(CHECKS))
print("findings to file:", len(failed))
print("by severity:", "critical", sev_counts["critical"], "high", sev_counts["high"],
      "medium", sev_counts["medium"], "low", sev_counts["low"])
print("filing order:", [c[1] for c in failed])
print("account-settings findings (not code):", [c[1] for c in failed if c[3] == "account-settings"])
print("log findings:", [c[1] for c in failed if c[3] == "log"])


def score(located, severity, fixes):
    total = located + severity + fixes
    if total >= 8:
        band = "ready"
    elif total >= 5:
        band = "fix-the-gaps"
    else:
        band = "rewatch"
    return (located, severity, fixes, total, band)


print("jonas:", score(1, 0, 1))
print("model:", score(4, 3, 3))
print("mixed:", score(3, 2, 2))
