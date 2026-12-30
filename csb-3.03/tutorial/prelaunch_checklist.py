"""CSB 3.03 Part 4 lab — the provided pre-launch checklist, run against the
provided as-found demo app (Part 3's patient, before hardening), plus the
self-scoring tally for the assessed filing exercise.
Plainly fictional provided data throughout; no network, no real key.
Run: python3 prelaunch_checklist.py"""

# The checklist: eight checks, in severity order, exactly as Part 1 tabled
# the eight findings (F1-F8). Each check names where to look and the fix
# a filed issue must propose. The spend alert check (K4) is an account-
# settings item: Part 3's lab deliberately left it out of the code.
CHECKS = [
    ("K1", "F1", "critical", "Key absent from visitor (client) code",
     "the code a visitor downloads", "move the key server-side, into an environment variable"),
    ("K2", "F2", "critical", "Key absent from the public repository and its history",
     "the public repository, including earlier versions", "revoke and rotate the key; keep it in an environment variable"),
    ("K3", "F3", "high", "Rate limit set from honest use",
     "the server endpoint, per caller per hour", "set a ceiling per caller per period, from real use"),
    ("K4", "F4", "high", "Spend alert set at a chosen line",
     "the provider account settings (not the code)", "set a spend alert in account settings, at a line chosen in advance"),
    ("K5", "F5", "high", "Allowlist names the accepted callers",
     "the server door, where callers arrive", "name the accepted callers; refuse the rest before any model call"),
    ("K6", "F6", "medium", "Startup log never prints the key",
     "the startup log line", "log that a key was loaded, with metadata only; never any part of the key"),
    ("K7", "F7", "medium", "Logs store metadata, not full prompts",
     "the log's default record", "log caller, outcome and prompt size in characters; never the full prompt"),
    ("K8", "F8", "low", "A written rotation plan exists for a leaked key",
     "the project's launch notes", "write the plan: revoke, issue a new key, assume every copy is hostile"),
]

# The as-found demo, as provided: every check fails. (Part 3 hardened four
# of these in code; the checklist is run here on the app as found, which is
# the state a pre-launch check exists to catch.)
AS_FOUND = {k: False for k, *_ in CHECKS}

from collections import Counter
failing = [c for c in CHECKS if not AS_FOUND[c[0]]]
counts = Counter(c[2] for c in failing)
print("checks run:", len(CHECKS))
print("findings to file:", len(failing))
print("by severity: critical", counts["critical"], "high", counts["high"],
      "medium", counts["medium"], "low", counts["low"])
print("filing order:", [c[1] for c in failing])
print("account-settings findings (not code):", [c[1] for c in failing if "account settings" in c[4]])
print("log findings:", [c[1] for c in failing if "log" in c[4]])

# Self-scoring tally for the assessed exercise.
# Marking exactly per Planning section 14 for CSB 3.03:
# findings real and located (4), severity ordered (3),
# fixes proposed not just problems listed (3) = 10.
def score(located, severity, fixes):
    total = located + severity + fixes
    band = "ready" if total >= 8 else "fix-the-gaps" if total >= 5 else "rewatch"
    return located, severity, fixes, total, band

# Jonas, the flawed specimen: one finding fully real and located (the rate
# limit), its severity called low instead of high, and one concrete fix.
print("jonas:", score(1, 0, 1))
# The model filing: all eight findings, located, in severity order, each
# with the fix its check names.
print("model:", score(4, 3, 3))
# A mixed filing used in the tutorial's scoring segment.
print("mixed:", score(3, 2, 2))
