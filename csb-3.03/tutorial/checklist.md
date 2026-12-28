# CSB 3.03 — Provided Pre-Launch Checklist (Part 4 §3b)

Eight checks, in severity order — the same eight findings Part 1 tabled, each naming where to look and the fix a filed issue must propose. K4 is an account-settings item: Part 3's lab deliberately left the spend alert out of the code, and this checklist is where it is asked for.

| Check | Severity if failed | Check (pass standard) | Where to look | Fix a filed issue must propose |
|---|---|---|---|---|
| K1 (F1) | Critical | Key absent from visitor (client) code | The code a visitor downloads | Move the key server-side, into an environment variable |
| K2 (F2) | Critical | Key absent from the public repository and its history | The public repository, including earlier versions | Revoke and rotate the key; keep it in an environment variable |
| K3 (F3) | High | Rate limit set from honest use | The server endpoint, per caller per hour | Set a ceiling per caller per period, from real use |
| K4 (F4) | High | Spend alert set at a chosen line | The provider account settings (not the code) | Set a spend alert in account settings, at a line chosen in advance |
| K5 (F5) | High | Allowlist names the accepted callers | The server door, where callers arrive | Name the accepted callers; refuse the rest before any model call |
| K6 (F6) | Medium | Startup log never prints the key | The startup log line | Log that a key was loaded, metadata only; never any part of the key |
| K7 (F7) | Medium | Logs store metadata, not full prompts | The log's default record | Log caller, outcome and prompt size in characters; never the full prompt |
| K8 (F8) | Low | A written rotation plan exists for a leaked key | The project's launch notes | Write the plan: revoke, issue a new key, assume every copy is hostile |

Run against the provided demo app as found, all eight checks fail — which is the state a pre-launch check exists to catch.
