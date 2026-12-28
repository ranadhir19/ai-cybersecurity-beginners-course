# CSB 3.04 — Your personal security playbook

Companion material for Topic 3.04 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). Calm decisions made once beat frantic decisions made under pressure. This topic assembles the learner's one-page personal security playbook from earlier course exercises (Accounts from CSB 1.02 Part 4, Data rules from CSB 3.01 Part 4, Verification protocol from CSB 1.04 Part 4, and the Incident hour in fixed order: contain, preserve, report, recover), pairs it with six maintenance habits on a weekly/monthly/quarterly rhythm, walks through a hands-on backup restore test and guided ten-account review pass, and concludes with an assessed written rehearsal of a fictional parcel-fee incident hour.

All people, accounts, messages, backup files and scenarios in this folder are fictional and written for this course. Nothing here touches a real account, device or provider: every listing runs locally on provided fictional data, and incident response is taught from the defender's side.

## Files

- `specimens.md` — Part 1's cold-open specimen (§3a: Tomas's fictional bank message with an address wrong by two letters and his four impulses) and the story and concept cards (§3b).
- `playbook-sections.csv` — Part 1's four playbook sections traced to their source course exercises as data.
- `rhythm-habits.csv` — Part 1's six maintenance habits by rhythm (1 weekly, 1 monthly, 4 quarterly) as data.
- `playbook_summary.py` — Part 1 §3c's read-only counting listing (4 playbook sections, 4 written; 6 rhythm habits: weekly 1, monthly 1, quarterly 4).
- `boards.md` — Part 2's boards B1–B2 and the rhythm strip: the four-verb incident hour (§3a), the one-page playbook (§3b), and the six-habit rhythm strip (§3c).
- `incident-hour.csv` — Part 2 §3a's four incident-hour verbs in fixed order (`contain`, `preserve`, `report`, `recover`) as data.
- `timeline_and_playbook.py` — Part 2 §3d's read-only listing verifying the fixed incident-hour order, pinned action counts, playbook section sources, and rhythm counts.
- `lab/practice-data.md` — Part 3's practice backup table and ten-account review table (§3a), honest expected-output note (§3d), and learner run sheet (§3e).
- `lab/manifest.csv` — Part 3 §3a/§3b's six practice backup files with manifest sizes, stored sizes, and SHA-256 checksums.
- `lab/accounts.csv` — Part 3 §3a/§3c's ten provided fictional accounts as data.
- `lab/restore_test.py` — Part 3 §3b's restore test listing (6 files in manifest, 6 restored, 5 verified OK, 1 failed checksum — `recipe-card.txt` truncated at 31 of 61 bytes — 322 of 383 bytes verified OK, verdict `RESTORE INCOMPLETE`).
- `lab/account_review.py` — Part 3 §3c's guided account-review listing (10 accounts reviewed, 6 needing action, 4 clean; reused password 3, no passkey 4, recovery not survivable 4).
- `lab/restore_and_review.py` — Part 3's combined lab listing running both the restore test and the guided account-review pass together.
- `tutorial/specimen-rehearsal.md` — Part 4 §3a's flawed specimen rehearsal by Nadia (scored 2 of 10: order 1 of 3, preservation 0 of 3, report routes 0 of 2, playbook complete 1 of 2 — rewatch band).
- `tutorial/scenario-card.md` — Part 4 §3b's provided Friday-evening parcel-fee scenario card.
- `tutorial/model-rehearsal.md` — Part 4 §3d's model written rehearsal for Tomas (fixed order, four preserved items before cleanup, two named pre-chosen report routes, all four playbook sections used — 10 of 10, ready band), revealed only after your own attempt.
- `tutorial/rehearsal_tally.py` — Part 4 §3c and §3e's rehearsal verification and self-scoring tally listing (Nadia 2 rewatch, model 10 ready, mixed 6 fix-the-gaps).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 incident-hour rehearsal with its marking rubric.
- `validate.py` — runs every listing in this folder, asserts every output the lessons narrate, and verifies all CSV data files.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic tests a provided fictional backup, reviews a provided fictional account table, and rehearses incident response for your own personal accounts and devices only; nothing here asks you to contact, test, or investigate any real message, account, system, or person other than your own providers through their own published routes.
