# CSB 2.03 Part 2 — Boards B1–B3 (repo-bound)

### 3b. Board B1 — the alert dissected field by field (repo-bound)

| Field | What the board shows | What the field earns |
|---|---|---|
| Number | 2417 | The ticket's name: two people can discuss the same knock without confusion |
| Time | 02:14, when the sensor wrote it | A timestamp of observation, not of any decision |
| Source | Identity sensor on the sign-in door | A named witness, watching sign-ins and nothing else |
| Account at stake | The finance mailbox (invoices, bank details, password reset messages) | Read before any verdict: what stands behind the door |
| Evidence | 14 failed sign-ins in 6 minutes, then 1 success; unfamiliar network address; unrecognised device; an hour this clerk never works | Plain and checkable: another analyst can recount every line |
| Severity | High — a stranger inside that mailbox could read bank details and reset other passwords | Judged from what the account holds |
| Confidence | Medium — travel or a new phone could explain part of the pattern | Judged only from the evidence, never from the stakes |
| Settling fact | *(empty on the board)* — whether the clerk herself signed in | The alert's first job: the one fact worth fetching first |

Teaching line printed under the board: "Severity is what is at stake. Confidence is how sure we are." (Part 1 §3b, carried verbatim so the two parts read as one topic.)

### 3c. Board B2 — severity × confidence 2×2, with the pins (repo-bound)

|  | Confidence high | Confidence below high |
|---|---|---|
| **Severity high (score 4–5)** | **Act now** — contain first, investigate while containing (pins: A1, A2) | **Check first** — fetch the settling fact urgently, before panic or relax (pins: A5, A6; Bramble 2417) |
| **Severity low (score 1–3)** | **Routine work** — done properly, closed with its reason (pin: A8) | **Watch or batch** — recorded, grouped with its kind, never ignored (pins: A3, A4, A7) |

Quadrant counts, computed by the §3e listing over Part 1's §3c table: act now 2, check first 2, routine work 1, watch or batch 3 — eight in all, exactly as W5 narrates. The board's binary split is stated on it: severity high means a score of four or five (Part 1's own threshold), and confidence high means the word high, with medium and low both falling on the check-first / watch side — which is why the Bramble alert, at medium confidence, pins in check first and not act now.

### 3d. Board B3 — the SOC day as a timeline (repo-bound)

- **Stops (left to right):** (1) handover in — open tickets inherited with reasons written down, not rumours; (2) queue scan — the whole waiting list read once for anything already burning; (3) triage hours — five minutes at a time: read the four fields, fetch the settling fact, decide close / watch / escalate, write the note (alert 2417 lives at this stop); (4) deeper investigations — the alerts tier one could not settle, followed across machines and accounts; (5) tuning — duplicates merged, alerts that never change a decision retired, so tomorrow's queue is shorter; (6) handover out — every open ticket named.
- **Tier owners marked on the line:** tier one owns stops 1–3 and 6, tier two owns stop 4 (and shares stop 5), tier three is marked off the daily line — called when an incident is confirmed and the response must be led.
- **AI stops marked on the line:** enrichment (fetching surrounding facts, at stop 3) and drafting (the summary and the triage note, at stops 3–4). No AI stop is drawn at any closure point.
- Teaching line printed under the timeline: "No alert disappears silently." (Part 1 §3b, carried verbatim.)
