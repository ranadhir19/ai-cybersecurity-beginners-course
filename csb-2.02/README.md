# CSB 2.02 — Malware and behaviour-based detection

Companion material for Topic 2.02 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). A fingerprint check can only name what somebody has already caught. This topic teaches the other guard: watching what a program does in a sandbox — the six malware families by their movement, ransomware's timeline and its three intervention moments, a small flag-counting classifier trained and honestly scored on provided logs, and the diagnosis that tells drift apart from a broken pipeline.

All programs, people, firms and studios in this folder are fictional and written for this course. Nothing here is live malware: every listing works on behaviour flags over provided fictional rows only, and detection is taught from the defender's side.

## Files

- `specimens.md` — Part 1's cold-open invoice-helper specimen (§3a), the fingerprint timeline, family cards, ransomware timeline and behaviour profile (§3b), and Part 2's specimen note (§3a).
- `programs.csv` — Part 1's ten provided fictional programs as data (five behaviour flags plus the true label, supplied for this lesson only).
- `behaviour_counts.py` — Part 1 §3c's read-only counting listing (5 benign / 5 malicious; rapid file changes 3; exactly one flag on 3 programs, all benign; two or more flags on 5 programs, all malicious).
- `boards.md` — Part 2's boards B1–B3: the six-family table, the ransomware timeline with its three intervention rings, and one file drawn in two views (signature vs behaviour).
- `family-table.csv` — Board B1's family table as provided data.
- `two_views.py` — Part 2 §3e's two-views listing (invoice helper: 2 flags, two-or-more pattern, malicious; backup tool: 1 flag, one-flag-or-fewer pattern, benign).
- `classifier/corpus.md` — Part 3's provided table and split (§3a: 6 training / 4 held-out, T1/T3 the planted pair at score 2), the learned-weights table (§3b), and the verdict table with feature citations (§3e).
- `classifier/classifier.py` — Part 3 §3c's flag-counting classifier (weights 1/2/0/1/1; training scores benign [0, 1, 0], malicious [3, 2, 3]; threshold 1.5; train 6 of 6 — memory, not skill; held-out 2 blocked malicious / 0 delivered / 1 blocked benign / 1 delivered benign; accuracy 0.75).
- `classifier/citations.py` — Part 3 §3d's feature-citation listing, run after `classifier.py` in the same session (it reuses its weights, score(), predict() and test): the mod manager carried by contacts_unknown_address (2) alone; the trojan updater by contacts (2), keystrokes (0) and hiding (1).
- `classifier/verdict-table.md` — Part 3 §3f's expected output: the learner's verdict table with feature citations, training score never quoted as skill.
- `tutorial/results-table.md` — Part 4's six-month results table (§3b: a four-month drift slope, then a one-month broken-pipeline step) and the 1 May operations note (§3c).
- `six-month-results.csv` — The §3b six-month table as provided data.
- `tutorial/specimen-diagnosis.md` — Part 4 §3a's flawed specimen diagnosis (drift only; scored 2 of 10).
- `tutorial/model-diagnosis.md` — Part 4 §3d's model diagnosis (both failure shapes, repair-then-retrain, threshold held; 10 of 10), revealed only after your own attempt.
- `tutorial/six_month_table.py` — Part 4 §3e's listing (six monthly lines matching §3b; Jan–Apr slide 93.0 → 87.0; Apr→May step 18.5; May misses not slow-start 44).
- `tutorial/tally.py` — Part 4 §3f's self-scoring tally (specimen 2, rewatch band; model 10, ready band; mixed 6, fix-the-gaps band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic watches provided fictional behaviour logs from the defender's side; nothing here uses live malware, teaches building or operating it, or directs any action at any other person's or organisation's system.
