# CSB 2.03 — Security operations and alert triage

Companion material for Topic 2.03 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). An alert is a knock, not a verdict. This topic teaches how a security operations centre reads that knock: severity (what is at stake) kept separate from confidence (how sure we are), the severity × confidence 2×2 and its four jobs — act now, check first, routine work, watch or batch — a mechanical sorting and annotation lab on a provided queue, and an assessed ordering of a fresh provided queue in which every deferred alert is named, with its reason and its promotion condition.

All alerts, people, firms and colleges in this folder are fictional and written for this course. Nothing here touches a real system: every listing works on provided fictional alert rows only, and triage is taught from the defender's side.

## Files

- `specimens.md` — Part 1's cold-open specimen, Alert 2417 (§3a), the journey strip, SOC card, 2×2 preview and five-minute triage card (§3b), and Part 2's specimen note (§3a).
- `alerts.csv` — Part 1's eight provided fictional alerts as data (severity 1–5, confidence low/medium/high).
- `alert_counts.py` — Part 1 §3c's read-only counting listing (8 alerts; high severity 4; high confidence 3; both high 2, first A1 and A2; high severity without high confidence 2).
- `boards.md` — Part 2's boards B1–B3: the alert dissected field by field, the severity × confidence 2×2 with its pins, and the SOC day as a timeline.
- `quadrant.py` — Part 2 §3e's quadrant listing (act now 2, check first 2, routine work 1, watch or batch 3; the Bramble alert 2417 places in check first).
- `triage/queue.md` — Part 3's provided Harbourline Foods queue (§3a), the sorting rule in one table (§3b), the three triage notes (§3e), and the expected output (§3f).
- `queue-part3.csv` — Part 3's twelve provided fictional alerts (Q01–Q12) as data.
- `triage/sorting.py` — Part 3 §3c's sorting listing (act now 3, check first 3, routine work 1, watch or batch 5; order Q01, Q09, Q03, Q02, Q06, Q04, Q05, Q08, Q11, Q10, Q07, Q12).
- `triage/annotations.py` — Part 3 §3d's annotation listing, run after `sorting.py` in the same session (it reuses its `ordered` and `quadrant()`): twelve annotated lines, closing "annotated: 12 of 12", with Q12 merged into Q07 in writing.
- `tutorial/queue.md` — Part 4's provided Westmere College queue (§3b: R01–R12, fresh material, not Part 3's queue).
- `queue-part4.csv` — Part 4's twelve provided fictional alerts (R01–R12) as data.
- `tutorial/specimen-ordering.md` — Part 4 §3a's flawed specimen ordering (severity-only order, vague actions, four alerts left unnamed as "later"; scored 2 of 10).
- `tutorial/model-ordering.md` — Part 4 §3c's model ordering (10 of 10) and §3e's annotation note, revealed only after your own attempt.
- `tutorial/ordering.py` — Part 4 §3d's ordering listing (act now 3, check first 3, routine work 2, watch or batch 4; order R01, R03, R02, R04, R06, R05, R07, R08, R09, R11, R10, R12; annotated 12 of 12, R12 merged into R10 in writing).
- `tutorial/tally.py` — Part 4 §3f's self-scoring tally (specimen 2, rewatch band; model 10, ready band; mixed 7, fix-the-gaps band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic orders and defends triage decisions on provided fictional alert data from the defender's side; the one scanning alert in each queue is a scheduled scan confirmed as holding written permission, and nothing here directs any action at any other person's or organisation's system.
