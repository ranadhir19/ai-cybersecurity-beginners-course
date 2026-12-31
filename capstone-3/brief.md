# Capstone 3 — The provided data specification and starter thresholds (Brief §3a–§3b)

Video 1 of 2 for the Module 3 and course capstone. The sealed period's key is NOT in this file: it lives in `reference-key.md`, published with the Walkthrough video (video 2 of 2). File your filing before you read it. The baseline period (14 days, 84 account-days, verified clean) is tuning data: the packs state its measured ranges (§3b below) rather than its rows, and no baseline score is ever a headline.

### 3a. The provided data specification (C1 shows the cold-open card only; all logs are repo-bound as plain text data files)

**The organisation (fictional):** Alder House, a six-person accountancy practice. Staff accounts: ana, ben, cara, dev, elena, farid. Every log row carries exactly five fields: **day, account, sign-ins that day, sign-ins at unusual hours that day** (before 06:00 or after 20:00, the practice's own stated working pattern), **new devices that day** (devices the account had never signed in from before). No other fields exist; a detector built on fields the logs do not contain is fiction (C3).

**Baseline period (tuning data, open):** 14 days × 6 accounts = **84 account-days**, verified clean (no attack day in it), provided with its measured ranges stated in §3b. The learner may study and tune on this period freely.

**Sealed period (judged data):** 7 days × 6 accounts = **42 account-days**, reproduced in full as the data table inside the §3c listing (the listing is the data file's twin; the two must never drift). Its grader's key is NOT shown in this Brief video; it lives in §3d of this pack and in the repo's scoring file, and is published with the Walkthrough.

**The cold-open card (C1; three rows of the sealed period, shown unmarked):**

> **farid, day 2:** 5 sign-ins, 0 at unusual hours, 1 new device · **farid, day 3:** 5 sign-ins, 0 at unusual hours, 1 new device · **farid, day 4:** 5 sign-ins, 0 at unusual hours, 1 new device.

Teaching note printed under the data card: the sealed week carries the two planted traps Planning §7 dimension 6 requires, one in each direction — a benign anomaly (an unusual day that is fully explained: §3d names two flagged false alarms, of which Cara's day 2 is the filed early-shift "Tuesday") and a safe-looking attack (the cold-open rows themselves: normal counts, normal hours, keyed attack — recognition depth only, §3d).

### 3b. The baseline summary and the starter thresholds (declared from the tuning period, before any sealed run)

Measured on the 84 baseline account-days, and stated on the board and in the §3c listing's header: daily sign-ins per account-day range **2 to 7**; unusual-hour sign-ins per account-day range **0 to 1**; new devices per account-day range **0 to 1**. The starter detector therefore flags an account-day when **sign-ins reach 9 or more** (above the baseline maximum, with a margin), **or unusual-hour sign-ins reach 2 or more**, **or new devices reach 2 or more**. These are the reference thresholds, not the only defensible ones: a learner's own thresholds earn their marks by being derived from the baseline and fixed before the sealed run (§4), never by matching these. **Declared teaching price:** every flagged day costs **12 analyst-minutes** of human review — a stated teaching figure in CSB 2.04's manner, used for all false-alarm pricing in this capstone.
