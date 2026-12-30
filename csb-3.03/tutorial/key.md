# CSB 3.03 Part 4 — Model filing and self-scoring tally (revealed only after the exercise window; per Planning §14)

### 3d. The model filing (revealed only after the exercise window; per Planning §14)

The eight issues as they should be filed against the as-found demo, in severity order — each located, each carrying its fix:

| Issue | Finding (located) | Severity | Proposed fix |
|---|---|---|---|
| F1 | API key sitting in visitor (client) code — the program text every browser downloads | Critical | Move the key server-side, into an environment variable, outside the code |
| F2 | API key committed to a public repository — in the repository and its earlier versions | Critical | Revoke and rotate the key; keep the new key in an environment variable only |
| F3 | No rate limit on calls per caller — at the endpoint | High | Set a ceiling from honest use (the demo's own: 5 calls per caller per hour) |
| F4 | No spend alert set — in the provider account settings, where the control lives | High | Set the alert in account settings, at a line chosen in advance |
| F5 | Endpoint open to any caller, no allowlist — at the server door | High | Name the accepted callers (the demo's three classmates); refuse the rest before any model call |
| F6 | Startup log prints the key — the startup log line | Medium | Log that a key was loaded, with time and outcome; never any part of the key |
| F7 | Full user prompts stored in logs by default — the log's default record | Medium | Log metadata only: caller, outcome, prompt size in characters |
| F8 | No plan to rotate the key after a leak — the launch notes, where the plan should be | Low | Write the plan now: revoke, issue a new key, assume every copy is hostile |

Score: findings real and located 4 of 4 (all eight findings, each located); severity ordered 3 of 3 (filed in the checklist's order, labels exactly Part 1's); fixes proposed 3 of 3 (every issue carries the fix its check names) = **10 of 10, ready band** — exactly as the §3c tally's model row computes.

### 3e. Self-scoring tally artefact (verified by running it)

The tally is the scoring half of the §3c listing (`score(located, severity, fixes)` returning the three column marks, the total, and the band: 8 or better ready; 5 to 7 fix-the-gaps; 4 or below rewatch). Verified rows, from the §3c run: Jonas (1, 0, 1, 2, rewatch); model (4, 3, 3, 10, ready); mixed (3, 2, 2, 7, fix-the-gaps) — the mixed filing (most findings located, one severity inversion, most fixes concrete) is the middle example T7's bands describe.

### 3f. Expected output (per Planning §14)

The learner's filed issues for their own project or the demo — one per failed check, in severity order, each located and carrying a proposed fix — self-scored against §3d with the §3e tally. A list of problems with no locations, no order or no fixes is the diary Jonas filed, and scores as his did.

---
