# CSB 3.03 — Model Filing (Part 4 §3d)

> Reveal only after your own cold attempt in the exercise window.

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

**Score:** findings real and located 4 of 4; severity ordered 3 of 3; fixes proposed 3 of 3 = **10 of 10, ready band**.
