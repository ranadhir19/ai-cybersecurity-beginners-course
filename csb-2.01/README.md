# CSB 2.01 — Detection as classification: the mail gateway

Companion material for Topic 2.01 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). Every email gets a verdict. This topic teaches detection as classification: features valued by how expensive they are to fake, the two asymmetric errors (a delivered lure and a silently eaten invoice), and the threshold as a policy choice whose prices — not a headline accuracy figure — decide which trade is wise.

All messages, people, firms and inboxes in this folder are fictional and written for this course. Unit costs are declared teaching figures, printed as such wherever they appear; no figure here is a measurement of any real gateway.

## Files

- `specimens.md` — Part 1's cold-open pair (payroll warning / supplier invoice), the river, refresh and feature-cost ladder (§3b), and Part 2's payroll specimen in full (§3a).
- `messages.csv` — Part 1's ten provided fictional messages as data (name, link_lies, urgent_words, sender_authorised, label).
- `count_messages.py` — Part 1 §3c's read-only counting listing (5 spam / 5 wanted; 4 lying links, all spam; exactly 1 wanted message — the supplier reminder — whose sender is not authorised).
- `boards.md` — Part 2's boards B1–B3: the six-row feature table, the priced confusion matrix on the 200-message river, and the threshold slider at three fixed positions.
- `feature-table.csv` — Board B1's feature table as provided data.
- `matrix_and_threshold.py` — Part 2 §3e's listing (cautious 183 correct, bill 400; balanced 189, bill 460; permissive 169, bill 1,520; balanced accuracy 0.945; base-rate blocked pile 109, of which 100 wanted).
- `classifier/corpus.md` — Part 3's provided corpus (16 training messages, 10 held-out messages, T9/T10 the planted pair), the §3b counting table, and the §3e evidence card.
- `classifier/classifier.py` — Part 3 §3c's word-counting classifier (train 16 of 16 — memory, not skill; held-out 4 blocked spam / 1 delivered / 1 blocked wanted / 4 delivered wanted; accuracy 0.8; error bill 70; vocabulary 96, training totals 73/66).
- `classifier/margins.py` — Part 3 §3d's margin listing, run after `classifier.py` in the same session (it reuses its `scores()`): margins in T1–T10 order, with T9 at −4.29 and T10 at +4.95 — both errors confident.
- `classifier/error-reading.md` — Part 3 §3f's expected output: the written error reading template (raw accuracy alone fails).
- `tutorial/scenarios.md` — Part 4's three fictional deployment scenarios with their declared teaching prices and priced tables (A bookkeeper, B charity payments desk, C community club).
- `tutorial/specimen-answers.md` — Part 4 §3a's flawed specimen answers ("balanced" everywhere; scored 3 of 12).
- `tutorial/model-answers.md` — Part 4 §3g's model answers (permissive / cautious / balanced; 12 of 12), revealed only after your own attempt.
- `tutorial/priced_tables.py` — Part 4 §3e's listing (A best permissive at 520; B best cautious at 500; C best balanced at 560).
- `tutorial/tally.py` — Part 4 §3f's self-scoring tally (specimen 3, rewatch band; model 12, ready band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic governs a defender's own filter on provided fictional mail; nothing here directs any action at any other person's or organisation's system.
