# CSB 2.04 — The firewall project (Part 3)

## The two flagged minutes (shown in C1; the cold open)

| Flag | What the log recorded | The truth (the lab's answer key, revealed in C5) |
|---|---|---|
| Minute M06, Mix A | 27 knocks in one minute, the numbered doors worked through in order | A genuine burst of door-knocking by strangers — an attack beginning |
| Minute M11, Mix A | 19 knocks in one minute, all from inside the building | The building's own update service on its monthly round — a Tuesday |

Why this artefact works for a Coding Session: the learner has already taken a position on both flags before any code is written (C1 asks what the rule actually saw), so the build that follows is recognised as the answer to a live question — and the pair carries the topic's central honesty in miniature: a flag is a distance from a baseline, and distance is a question, whichever way the settling fact falls.

## The project-growth card (summary of the session's build order; continued from Part 2's B2)

- **Stage 1 — Rules (already built, Module 1):** each simulated packet arrives; a rule allows it or blocks it; nothing is remembered.
- **Stage 2 — Fields (this session, §3c):** each packet records the port (the numbered door it knocks on), the protocol (the language it speaks), and the timestamp (when it arrived).
- **Stage 3 — Log (this session, §3c):** every decision, allowed or blocked, is written down, so the past can be counted instead of remembered.
- **Stage 4 — Rule over the log (this session, §3d):** the first detection rule, in plain words made exact: too many doors knocked in a minute — more than 10 knocks in one minute flags the minute.
- Teaching line printed under the card: "The simulator is small; the logic is the real logic." (Part 1 §3b, carried verbatim.)

## Expected output (Planning §14: working code + the false-alarm count stated, not hidden)

The learner's submission, in this form:

> **The working code:** the extended engine (packets carrying port, protocol, timestamp), the decision log it writes, the rate rule over that log, and the two-lines listing — all running clean on the provided data.
> **The flag tables:** for each mix, the windows flagged, with the mix's total knocks beside them.
> **The false-alarm count, stated in the open:** across both mixes — how many flags, how many genuine, how many false alarms — priced in analyst-minutes at the declared five minutes a check. A submission that reports only the genuine catches, or that buries the false-alarm count, fails the lab on the honesty standard of Planning §6 regardless of its code.
