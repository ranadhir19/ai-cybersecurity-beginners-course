# CSB 3.03 — Flawed Specimen Filing: Jonas (Part 4 §3a)

Filed by the fictional learner Jonas against the provided demo app as found — four issues:

| Issue | As filed | What is wrong with it |
|---|---|---|
| J1 | "The code looks messy — tidy it before launch." No location, no severity, no fix beyond tidying. | Not a checklist finding at all: no check names tidiness, and nothing in it is located. |
| J2 | "No rate limit — low priority, a billing tidy-up; add a limit sometime after launch." Located at the endpoint; proposes a ceiling. | The finding is real and located (the filing's one located mark) and the ceiling is a real fix (its one fix mark) — but the severity is wrong: high, not low, and a rate limit is a security control, not a billing feature. |
| J3 | "The logs store too much — clean them up." No location, no severity. | Real in direction, located nowhere: it merges two separate findings (F6 the startup line printing the key; F7 full prompts stored) into one unlocated note, and "clean them up" proposes nothing a builder could do. |
| J4 | "The key looks safe — it is buried small in the code, nobody reads code that closely." No issue filed. | Reports the opposite of the two critical findings (F1, F2) and rests on the misconception that obscurity protects a key. Client code is always readable; small print is still print. |

**Omissions:** F1, F2, F4, F5, F8, and F6/F7 as located findings.

**Score:** real and located 1 of 4 (J2 only); severity ordered 0 of 3 (the one severity named is inverted); fixes proposed 1 of 3 (J2's ceiling only) = **2 of 10, rewatch band**.
