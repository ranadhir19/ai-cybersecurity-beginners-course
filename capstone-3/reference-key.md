# Capstone 3 — The grader's reference key (Brief §3d)

NOT shown in the Brief video; published with the Walkthrough video. File your filing before you read this key.

### 3d. The grader's reference key (NOT shown in this video; published with the Walkthrough; repo reference material)

| Item | Reference result |
|---|---|
| Baseline period | 84 account-days (14 days × 6 accounts), verified clean; ranges in §3b — tuning data only, never a headline score |
| Sealed period | 42 account-days (7 days × 6 accounts): **5 attack days / 37 no-attack days** |
| Reference run, four counts | Caught attacks 2 · missed attacks 3 · false alarms 3 · quiet days correct 34 |
| Held-out accuracy (supporting figure, quoted last) | 36 of 42 = 0.8571 |
| Headline metric | Attack catch rate: 2 of 5 = 0.4, with the false-alarm count (3) and its price reported beside it |
| False-alarm bill at §3b's price | 3 × 12 = 36 analyst-minutes |
| The caught attacks | Day 3 ana (14 sign-ins, 4 at unusual hours — volume and hours both break the baseline) and day 5 ben (12 sign-ins, 3 at unusual hours, 2 new devices — all three fields break it) |
| The missed attack (the safe-looking trap; the C1 cold open) | Farid, days 2–4: one episode spread thin across three ordinary days — 5 sign-ins each, none at unusual hours, one new device each day, a different device each day. No single day breaks any threshold, so a one-day-at-a-time detector misses all three days; the pattern exists only across days, in the device column. Recognition depth only: the key states what the rows look like, never how such sign-ins are produced |
| The false alarms (3) | Day 2 cara — the benign-anomaly trap, the "Tuesday": 7 sign-ins, 3 at unusual hours, flagged on hours; fully explained by her filed early-shift week (client payroll deadline, starts at 05:30, on record before the week began). Day 4 elena — 10 sign-ins, flagged on volume; explained by the practice's payroll-deadline day, a bulk filing run in her own name. Day 1 ben — 9 sign-ins, flagged on volume; reviewed and unexplained, and keyed no attack: an honest false alarm with no story attached, priced like the others |
| The detector's stated limit (the honesty paragraph's required content) | It reads one account-day at a time and counts, not people: it cannot see a pattern spread across days (the missed episode), cannot read an explanation filed in another system (both explained false alarms), and cannot judge intent. A filing that omits any of these three limits has not finished its evaluation |

Keyed counts (asserted by §3h): 42 sealed account-days, 5 attack / 37 no attack; the two planted traps are Farid days 2–4 (the safe-looking attack, also the C1 cold open) and Cara day 2 (the benign anomaly, the "Tuesday"), satisfying Planning §7 dimension 6 in both directions. Topic coverage: the baseline, thresholds and false-alarm budget are CSB 2.04's; the four-count discipline and the accuracy-last reading are CSB 2.01's and Capstone 2's; the playbook sections are CSB 1.02, 1.04, 3.01, 3.02 and 3.04's own exercises (§3g).
