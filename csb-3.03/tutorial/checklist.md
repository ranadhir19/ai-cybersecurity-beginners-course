# CSB 3.03 Part 4 — Jonas's flawed specimen filing and the provided pre-launch checklist

### 3a. Jonas's flawed specimen filing (shown in T1, re-marked in T7)

Filed by the fictional learner Jonas against the provided demo app as found — four issues:

| Issue | As filed | What is wrong with it |
|---|---|---|
| J1 | "The code looks messy — tidy it before launch." No location, no severity, no fix beyond tidying. | Not a checklist finding at all: no check names tidiness, and nothing in it is located. |
| J2 | "No rate limit — low priority, a billing tidy-up; add a limit sometime after launch." Located at the endpoint; proposes a ceiling. | The finding is real and located (the filing's one located mark) and the ceiling is a real fix (its one fix mark) — but the severity is wrong: high, not low, and a rate limit is a security control, not a billing feature (Planning §14 misconception 2). |
| J3 | "The logs store too much — clean them up." No location, no severity. | Real in direction, located nowhere: it merges two separate findings (F6 the startup line printing the key; F7 full prompts stored) into one unlocated note, and "clean them up" proposes nothing a builder could do. |
| J4 | "The key looks safe — it is buried small in the code, nobody reads code that closely." No issue filed. | Reports the opposite of the two critical findings (F1, F2) and rests on misconception 1: obscurity protects a key. Client code is always readable; small print is still print. |

Omissions (findings the checklist required and Jonas never filed): F1, F2, F4, F5, F8, and F6/F7 as located findings. Score, per §4's marking: real and located 1 of 4 (J2 only); severity ordered 0 of 3 (the one severity named is inverted); fixes proposed 1 of 3 (J2's ceiling only) = **2 of 10, rewatch band** — exactly as T1 and T7 narrate.

### 3b. The provided pre-launch checklist (the assessed instrument; repo-bound)

Eight checks, in severity order — the same eight findings Part 1 tabled (§3c of the Part 1 pack), each naming where to look and the fix a filed issue must propose. K4 is an account-settings item: Part 3's lab deliberately left the spend alert out of the code, and this checklist is where it is asked for.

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

Run against the provided demo app as found, all eight checks fail — which is the state a pre-launch check exists to catch (Part 3 hardened four of them in code; the checklist here is run on the app as found).
