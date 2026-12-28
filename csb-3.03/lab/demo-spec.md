# CSB 3.03 — Hardening Lab Specimens and Run Sheet (Part 3)

## Provided demo app and probes (Part 3 §3a)

The provided demo app is Nia's notes summariser from Part 1, rebuilt as a small program: one function that answers a caller's prompt with a summary. As found (`before_demo.py`) it carries the four code faults; hardened (`after_demo.py`) it carries the four repairs.

- **Probe set 1 (before):** 7 calls — Nia ×1 (`"summarise my biology notes"`), a stranger ×6 (`"summarise this page"` once, then `"again"` ×5).
- **Probe set 2 (after):** 9 calls — Nia ×1 (`"summarise my biology notes"`), the stranger ×1 (`"summarise this page"`), Sam ×6 (`"one more page"`), Priya ×1 (`"summarise my history notes"`).

All callers, prompts and the key (`DEMO-KEY-0000`) are fictional provided data.

One hardened log line (C5):

```
call: caller=nia outcome=answered prompt_chars=26 key=REDACTED
```

## Before/after comparison (Part 3 §3d)

| Measure (provided probes) | As found | Hardened |
|---|---|---|
| Calls accepted | 7 of 7 (every caller) | 7 of 9 (allowlisted callers, under the ceiling) |
| Stranger calls answered | 6 | 0 (refused at the door) |
| Calls by one welcomed caller in a row | unlimited | 5 answered, the 6th refused (rate limit) |
| Log lines containing the key | 7 | 0 |
| Log lines storing a full prompt | 7 | 0 |
| Honest work done (Nia / Sam / Priya summaries) | Nia's 1 | all 7 honest calls answered |

Honesty limit (C7): the probes are provided and polite; passing them proves the controls work as written, not that every possible attack is impossible.

## Learner's run sheet (Part 3 §3e)

1. Run the as-found version (`before_demo.py`); reproduce the before numbers (7 of 7; 7; 7) yourself.
2. Apply the four repairs in order — key into the environment variable, allowlist, rate limit, safe log — running the probes after each repair and noting which number each repair moves.
3. Retune: the class grows to six classmates. Update the allowlist, and state in one sentence what the rate limit should be now and why (set from real use, not copied).

Expected output: the learner's completed run sheet with both probe outputs and the retune sentence. Raw "it runs" with no probe output fails the sheet: the verdict is the evidence, not the exit code.
