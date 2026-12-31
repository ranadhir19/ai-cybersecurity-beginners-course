# Capstone 3 Walkthrough — The revealed key and lens table (Walkthrough §3a–§3b)

Revealed day by day in the Walkthrough video (video 2 of 2). File your filing before you read this table.

### 3a. The revealed key (shown day by day in W2–W5, in sealed-week order; identical in substance to Brief §3d, computed from Brief §3c)

Columns are the logs' own five fields (day, account, sign-ins, unusual-hour sign-ins, new devices), then the key verdict and the reference detector's verdict under the Brief §3b starter thresholds (flag when sign-ins reach 9 or more, or unusual-hour sign-ins reach 2 or more, or new devices reach 2 or more).

| Day | Account | Sign-ins | Unusual-hour | New devices | Key | Detector | Result |
|---|---|---|---|---|---|---|---|
| Day 1 | ana | 5 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 1 | ben | 9 | 0 | 0 | no attack | FLAG | False alarm |
| Day 1 | cara | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 1 | dev | 3 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 1 | elena | 6 | 1 | 0 | no attack | quiet | Quiet day — correct |
| Day 1 | farid | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 2 | ana | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 2 | ben | 5 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 2 | cara | 7 | 3 | 0 | no attack | FLAG | False alarm |
| Day 2 | dev | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 2 | elena | 5 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 2 | farid | 5 | 0 | 1 | attack | quiet | Missed attack — false negative |
| Day 3 | ana | 14 | 4 | 1 | attack | FLAG | Caught attack — correct |
| Day 3 | ben | 6 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 3 | cara | 5 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 3 | dev | 3 | 1 | 0 | no attack | quiet | Quiet day — correct |
| Day 3 | elena | 6 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 3 | farid | 5 | 0 | 1 | attack | quiet | Missed attack — false negative |
| Day 4 | ana | 5 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 4 | ben | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 4 | cara | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 4 | dev | 5 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 4 | elena | 10 | 0 | 0 | no attack | FLAG | False alarm |
| Day 4 | farid | 5 | 0 | 1 | attack | quiet | Missed attack — false negative |
| Day 5 | ana | 6 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 5 | ben | 12 | 3 | 2 | attack | FLAG | Caught attack — correct |
| Day 5 | cara | 3 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 5 | dev | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 5 | elena | 5 | 1 | 0 | no attack | quiet | Quiet day — correct |
| Day 5 | farid | 4 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 6 | ana | 3 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 6 | ben | 3 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 6 | cara | 2 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 6 | dev | 6 | 1 | 1 | no attack | quiet | Quiet day — correct |
| Day 6 | elena | 3 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 6 | farid | 3 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 7 | ana | 2 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 7 | ben | 2 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 7 | cara | 2 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 7 | dev | 2 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 7 | elena | 2 | 0 | 0 | no attack | quiet | Quiet day — correct |
| Day 7 | farid | 2 | 0 | 0 | no attack | quiet | Quiet day — correct |

Reference totals (from §3c, matching Brief §3d): caught attacks 2 · missed attacks 3 · false alarms 3 · quiet days correct 34; held-out accuracy 36 of 42 = 0.8571 (supporting figure, quoted last); headline metric, the attack catch rate, 2 of 5 = 0.4, with the false-alarm count (3) and its price reported beside it; false-alarm bill 3 × 12 = 36 analyst-minutes at the Brief §3b declared teaching price. The caught attacks: day 3 ana (14 sign-ins, 4 at unusual hours) and day 5 ben (12 sign-ins, 3 at unusual hours, 2 new devices). The missed attack (planted trap 1, the safe-looking attack, also the Brief's C1 cold open): Farid, days 2–4 — 5 sign-ins each day, none at unusual hours, one new device each day, a different device each day; no single day breaks any threshold, so a one-day-at-a-time detector misses all three days; the pattern exists only across days, in the device column (recognition depth only). The false alarms (3): day 1 ben (9 sign-ins, flagged on volume; reviewed and unexplained, keyed no attack — an honest false alarm with no story attached); day 2 cara (planted trap 2, the benign anomaly, the "Tuesday": 7 sign-ins, 3 at unusual hours, flagged on hours; fully explained by her filed early-shift week, client payroll deadline, starts at 05:30, on record before the week began); day 4 elena (10 sign-ins, flagged on volume; explained by the practice's payroll-deadline day, a bulk filing run in her own name). The detector's three stated limits: it reads one account-day at a time, so it cannot see a pattern spread across days; it reads counts, not explanations filed in another system; and it counts, it does not judge people or intent.

### 3b. The lens table and the playbook checklist (B3's and B4's content)

| Lens (Planning §6) | Marks | Where a miss sends the learner |
|---|---|---|
| Recognition and judgement | 10 (detector 6, playbook 4) | CSB 2.04 Parts 2 and 4 — thresholds defended from the baseline, the catch rate chosen as the headline; CSB 3.04 — the playbook's six sections complete and genuinely the learner's own choices. |
| Correct implementation | 10 (detector 6, playbook 4) | CSB 2.04 Part 3 — tune on the 84 baseline account-days only, run once on the sealed 42, file counts that reproduce; the playbook assembled from the named exercises, not rewritten from memory. |
| Evaluation honesty | 10 (detector 7, playbook 3) | CSB 2.01 Part 4 and CSB 2.04 — all four counts reported, false alarms priced, misses and limits named, the tuning score never headlined; no real secret anywhere on the playbook page. |
| Communication of findings | 10 (detector 5, playbook 5) | CSB 2.03 — an evaluation a stranger could re-run from the page; CSB 3.04 — a playbook actable under stress at two in the morning without inventing a step. |

**Playbook completeness checklist (identical to Brief §3g):** 1. Account promises (from CSB 1.02 Part 4); 2. Verification protocol (from CSB 1.04 Part 4 — the page records only THAT a code word exists, never the word); 3. Data rules for AI tools (from CSB 3.01 Part 4); 4. AI-tool habits (from CSB 3.02 Part 4 and CSB 3.03's pre-launch habits); 5. Maintenance rhythms (from CSB 3.04); 6. The incident hour — contain, preserve, report, recover, in that order (from CSB 3.04 Part 4). A playbook missing any section is incomplete however polished the rest; a playbook containing any real secret is returned unmarked for rewriting.
