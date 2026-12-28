import os
os.environ["NOTES_APP_KEY"] = "DEMO-KEY-0000"  # the lab sets the variable itself, to the same fake placeholder
ALLOWLIST = {"nia", "sam", "priya"}
RATE_LIMIT = 5  # calls per caller per hour, from the demo's stated use

def safe_log(log, caller, outcome, size):
    log.append(f"call: caller={caller} outcome={outcome} prompt_chars={size} key=REDACTED")

def call_after(caller, prompt, counts, log):
    if caller not in ALLOWLIST:
        safe_log(log, caller, "refused-not-allowlisted", len(prompt))
        return "refused: caller not on the allowlist"
    if counts.get(caller, 0) >= RATE_LIMIT:
        safe_log(log, caller, "refused-rate-limit", len(prompt))
        return "refused: rate limit reached"
    counts[caller] = counts.get(caller, 0) + 1
    key = os.environ["NOTES_APP_KEY"]  # server-side only; never logged
    safe_log(log, caller, "answered", len(prompt))
    return "summary written"

counts, log_after, results = {}, [], []
probes = [("nia", "summarise my biology notes"), ("stranger-1", "summarise this page")] + [("sam", "one more page")] * 6 + [("priya", "summarise my history notes")]
for c, p in probes:
    results.append(call_after(c, p, counts, log_after))
print("AFTER: probes:", len(probes), "answered:", results.count("summary written"), "refused:", len(probes) - results.count("summary written"))
print("AFTER: refused not allowlisted:", sum(1 for r in results if "allowlist" in r), "refused rate limit:", sum(1 for r in results if "rate limit" in r))
print("AFTER: log lines containing the key:", sum(1 for l in log_after if "DEMO-KEY" in l))
print("AFTER: log lines storing a full prompt:", sum(1 for l in log_after if "summarise" in l))
print("AFTER: calls per caller:", counts)
