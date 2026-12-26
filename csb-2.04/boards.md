# CSB 2.04 — Boards (Part 2)

## Board B1 — a week of logins plotted, three anomalies drawn three ways (repo-bound)

| Element | What the board shows | The first question it earns |
|---|---|---|
| Baseline band | Ordinary sign-in dots gathered inside the shaded 06:30–07:00 band, from the same town, usually six or seven page views before the day begins (Part 1 S3) | Read first: unusual has no meaning until normal is described |
| Point anomaly (drawn as one far dot) | The owner's 03:07 sign-in on Tuesday, hours below the band | What happened at that one moment? |
| Pattern anomaly (drawn as a burst of ticks) | Forty-two page views in four minutes inside that session, touching forgotten pages in order | What do the pace and order say? |
| Context anomaly (drawn as a ringed in-band dot) | A 07:00 sign-in on Sunday, the clerk's own hour, on the day the shop is closed | What else was true at the time? |

Teaching line printed under the board: "An anomaly is a distance from a baseline, and distance is a question." (Part 1's closing line, carried verbatim so the two parts read as one topic.)

## Board B2 — the project architecture, growing in four stages (repo-bound)

- **Stage 1 — Rules:** a small rules engine over simulated packets (Module 1): each packet arrives, a rule allows it or blocks it.
- **Stage 2 — Fields:** each packet now records the port (the numbered door it knocks on), the protocol (the language it speaks), and the timestamp (when it arrived).
- **Stage 3 — Log:** every decision, allowed or blocked, is written down, so the past can be counted instead of remembered.
- **Stage 4 — Rule over the log:** the first detection rule, in plain words: too many doors knocked in a minute.
- Teaching line printed under the board: "The simulator is small; the logic is the real logic." (Part 1 §3b, carried verbatim.)

## Board B3 — the false-alarm ledger (repo-bound)

- **The declared price:** checking one flag properly takes five analyst-minutes (Part 1 S7; the five-minute triage of CSB 2.03).
- **The provided hour, counted:** twelve one-minute windows, 75 knocks in total; 10 quiet windows holding 29 knocks (two, three, or four at a time); exactly 2 flagged windows — M06 at 27 knocks and M11 at 19 — holding 46 knocks between them; checking both flags costs 2 × 5 = 10 analyst-minutes.
- **The scaled day line:** twenty false alarms at the same price cost 20 × 5 = 100 analyst-minutes, every day, before any real attack is touched (Part 1 S7).
- Teaching line printed under the board: "The only dishonest setting is the one whose cost nobody counted." (Part 1 §3b, carried verbatim.)

