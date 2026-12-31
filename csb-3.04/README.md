# CSB 3.04 — Your security playbook and the incident hour

Companion material for Topic 3.04 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). This topic assembles the whole course into one page the learner already owns: a four-section playbook (accounts, data rules, verification protocol, incident hour), each section traced to the course exercise it came from, kept alive by a six-habit rhythm (one weekly, one monthly, four quarterly), and rehearsed against the incident hour in its fixed order — contain, preserve, report, recover. Part 3 tests the playbook honestly: a restore test on provided practice data that catches a truncated file and returns an INCOMPLETE verdict, and a guided account-review pass that flags six of ten provided accounts. Part 4 sets the assessed exercise: rehearse the incident hour in writing for a provided scenario, in the fixed order, with report routes named and the whole playbook page used.

All people, workplaces, messages, files and accounts in this folder are fictional and written for this course. Every listing works on provided fictional material only: the restore test copies provided practice bytes into a fresh in-memory folder and checks them against a provided manifest, and the account review reads a provided fictional table. Nothing here touches a real backup, a real account, or any other person's system.

## Files

- `specimens.md` — Part 1's cold-open specimen (§3a: the fictional bank message, judged before the playbook is revealed) and the story and concept cards (§3b).
- `playbook.csv` — Part 1 §3c's four playbook sections as data (Accounts, Data rules, Verification protocol, Incident hour; each traced to its source exercise and marked written).
- `rhythm.csv` — Part 1 §3c's six maintenance habits as data (weekly 1, monthly 1, quarterly 4).
- `playbook.py` — Part 1 §3c's read-only listing (4 sections, 4 written, 6 rhythm habits; weekly 1, monthly 1, quarterly 4).
- `boards.md` — Part 2's boards as provided tables: B1's incident hour with pinned actions (§3a), B2's one-page playbook (§3b), and the rhythm strip (§3c).
- `timeline.py` — Part 2 §3d's read-only listing (incident hour order contain, preserve, report, recover; actions pinned contain 2, preserve 3, report 2, recover 4; 4 sections; 6 rhythm habits).
- `lab/restore_and_review.py` — Part 3's lab listing, copied verbatim from the verified lab record: the restore test (6 restored, 5 verified OK, recipe-card.txt checksum FAIL, 322 of 383 bytes OK, verdict RESTORE INCOMPLETE) and the account-review pass (10 reviewed, 6 needing action, reused 3, no passkey 4, recovery not survivable 4).
- `lab/transcripts.md` — Part 3's provided practice data (§3a), its two listings with their verified outputs (§3b, §3c), the expected-output note (§3d), and the learner's run sheet (§3e).
- `tutorial/scenario.md` — Part 4 §3a's flawed specimen rehearsal (the fictional learner Nadia, scored 2 of 10) and §3b's provided scenario card, the assessed instrument.
- `tutorial/key.md` — Part 4 §3d's model rehearsal, revealed only after your own attempt (fixed order, actions contain 3 / preserve 4 / report 2 / recover 4, scored 10 of 10), with the §3e self-scoring tally and §3f expected output.
- `tutorial/rehearsal_tally.py` — Part 4 §3c's rehearsal listing, copied verbatim from the verified lab record (fixed order; actions 3/4/2/4; tally Nadia 2 rewatch / model 10 ready / mixed 6 fix-the-gaps).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic assembles your own playbook, tests a provided practice backup, reviews a provided fictional account table, and rehearses a fictional incident in writing; nothing here directs any action at any other person's or organisation's account, data, or system.
