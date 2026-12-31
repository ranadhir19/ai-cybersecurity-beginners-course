# Capstone 3 — The honest detector + your security playbook

Companion material for Capstone 3 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). The course ends the way a real watch ends: with a detector you built, a week of logs it had never seen, and numbers you must stand behind in writing, including the misses. Build a small log-anomaly detector on the provided sign-in logs of Alder House, a fictional six-person accountancy practice, run it once on the sealed week, price its false alarms instead of hiding them, and assemble the one-page personal security playbook the whole course has been writing in pieces.

All logs, people, practices, and numbers in this folder are fictional and written for this course. Logs are stored as plain data, never as anything you could act on against a real system.

## Files

- `brief.md` — the provided data specification and the starter thresholds (Brief §3a–§3b): Alder House, six staff accounts, five fields per log row; the baseline period (14 days, 84 account-days, verified clean, tuning data only) and its measured ranges; the sealed period (7 days, 42 account-days); the starter thresholds and the declared teaching price of 12 analyst-minutes per flagged day reviewed.
- `logs/sealed-logs.csv` — the sealed period as data: 42 account-days (day, account, sign-ins, unusual-hour sign-ins, new devices), parsed mechanically from the starter detector listing in `detector.py`, whose embedded table is this file's twin — the two must never drift. File your filing before you consult the key.
- `detector.py` — the starter detector listing (Brief §3c), extracted verbatim: 42 account-days; five flagged days (day 1 ben, day 2 cara, day 3 ana, day 4 elena, day 5 ben); caught attacks 2 / missed attacks 3 / false alarms 3 / quiet days correct 34; held-out accuracy 0.8571; attack catch rate 0.4; false-alarm bill 36 analyst-minutes.
- `reference-key.md` — the grader's reference key (Brief §3d), published with the Walkthrough video (video 2 of 2). File your filing before you read it.
- `demonstration.md` — the demonstration example (Brief §3e), the Brief's worked example; not graded material.
- `flawed-specimen-filing.md` — the flawed specimen filing (Brief §3f), the standard's counterexample: scored 14 of 40, and failed on honesty in any case.
- `filing-template.md` — the filing template (Brief §3g): five items, in order, with the scope line.
- `playbook-checklist.md` — the playbook completeness checklist (Brief §3g): six sections, each traced to the exercise it is assembled from. The page records locations and habits only — never a password, a code, a recovery code, or a code word itself.
- `tally.py` — the Brief's self-scoring tally artefact (§3h), extracted verbatim: key 5 attack days / 37 no-attack days; specimen sheet 14, rework band; perfect sheet 40, course-complete band; mixed sheet 31, fix-the-gaps band.
- `walkthrough/key-table.md` — the Walkthrough's revealed key, day by day (§3a), and its lens table (§3b), verbatim.
- `walkthrough/cross_check.py` — the Walkthrough's key cross-check and detector/tally artefact (§3c), extracted verbatim: cross-check 42 of 42 rows match the Brief key; the same four counts, accuracy, catch rate, and false-alarm bill as `detector.py`.
- `exercises.md` — the assessed capstone exercise and its marking, the published rubric (Brief §4): four lenses at 10 marks each, 40 in all; the detector carries 24 marks, the playbook 16; bands 36+ / 28–35 / 27 or below; the honesty fail rule.
- `validate.py` — runs the three listings in this folder, checks the sealed-logs data file against the detector's table, and asserts the outputs the videos narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This capstone is building and evaluation on the provided fictional logs only, plus a personal document about your own habits: you touch no real system, you test nobody's account, you probe nothing. Any work directed at a third party's system fails the capstone outright.
