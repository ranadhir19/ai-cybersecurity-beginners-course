# CSB 3.03 Part 3 — The demo-app lab: listings, verified outputs, comparison and run sheet

The lab listing itself is `harden_demo.py` in this folder, copied verbatim from the verified lab record. The sections below are the pack's own listings, verified outputs, before/after comparison and learner run sheet, reproduced exactly as authored.

### 3b. Listing 1 — the as-found run (run exactly as written; output verified)

```python
DEMO_KEY_BEFORE = "DEMO-KEY-0000"  # placeholder, as data only

def call_before(caller, prompt, log):
    log.append(f"startup/call: key={DEMO_KEY_BEFORE} caller={caller} prompt={prompt!r}")
    return "summary written"

log_before = []
probes_before = [("nia", "summarise my biology notes")] + [("stranger-1", "summarise this page")] + [("stranger-1", "again")] * 5
for c, p in probes_before:
    call_before(c, p, log_before)
print("BEFORE: calls accepted:", len(log_before), "of", len(probes_before))
print("BEFORE: log lines containing the key:", sum(1 for l in log_before if DEMO_KEY_BEFORE in l))
print("BEFORE: log lines storing a full prompt:", sum(1 for l in log_before if "prompt=" in l))
```

Verified output (run in this pack's authoring run, exactly as written):

```
BEFORE: calls accepted: 7 of 7
BEFORE: log lines containing the key: 7
BEFORE: log lines storing a full prompt: 7
```

### 3c. Listing 2 — the hardened run (run exactly as written; output verified)

```python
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
```

Verified output (run in this pack's authoring run, exactly as written):

```
AFTER: probes: 9 answered: 7 refused: 2
AFTER: refused not allowlisted: 1 refused rate limit: 1
AFTER: log lines containing the key: 0
AFTER: log lines storing a full prompt: 0
AFTER: calls per caller: {'nia': 1, 'sam': 5, 'priya': 1}
```

One hardened log line, shown verbatim on the C5 card and read aloud in C5: `call: caller=nia outcome=answered prompt_chars=26 key=REDACTED` (the prompt "summarise my biology notes" is 26 characters — the size is logged, the prompt is not).

### 3d. The before/after comparison (the lesson's expected output, per Planning §14)

| Measure (provided probes) | As found | Hardened |
|---|---|---|
| Calls accepted | 7 of 7 (every caller) | 7 of 9 (allowlisted callers, under the ceiling) |
| Stranger calls answered | 6 | 0 (refused at the door) |
| Calls by one welcomed caller in a row | unlimited | 5 answered, the 6th refused (rate limit) |
| Log lines containing the key | 7 | 0 |
| Log lines storing a full prompt | 7 | 0 |
| Honest work done (Nia / Sam / Priya summaries) | Nia's 1 | all 7 honest calls answered |

Planning §14's expected output — "the hardened app passing the provided abuse probes" — is this table, read off the two verified outputs line by line, with C7's limits attached: the probes are provided and polite, and passing them proves the controls work as written.

### 3e. The learner's run sheet (shown in C8; repo-bound)

1. Run the as-found version; reproduce the before numbers (7 of 7; 7; 7) yourself.
2. Apply the four repairs in order — key into the environment variable, allowlist, rate limit, safe log — running the probes after each repair and noting which number each repair moves.
3. Retune: the class grows to six classmates. Update the allowlist, and state in one sentence what the rate limit should be now and why (set from real use, not copied).
Expected output: the learner's completed run sheet with both probe outputs and the retune sentence. Raw "it runs" with no probe output fails the sheet, exactly as in Part 1 of Module 2's pattern: the verdict is the evidence, not the exit code.

---
