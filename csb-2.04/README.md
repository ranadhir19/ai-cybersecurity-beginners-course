# CSB 2.04 — Baselines, anomalies, and the detector that learns normal

Companion material for Topic 2.04 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). Unusual is a question, not a verdict. This topic teaches baselines as learned normality (the night-guard model), the three anomaly shapes — point, pattern, context — anomaly detection as the unlabelled sibling of classification, the course firewall project grown from allow/block rules to logged decisions to a first rate-based detection rule (with simple statistics and an isolation-style line beside it), false alarms priced openly in analyst-minutes, and an assessed exercise: four provided anomalies to judge — attack, Tuesday, or honestly unsettleable — with the settling evidence named for each.

All accounts, people, firms and traffic in this folder are fictional and written for this course. Nothing here touches a real network: every listing works on provided fictional simulator data only, and detection is taught from the defender's side.

## Files

- `specimens.md` — Part 1's cold-open Willow Lane specimen (§3a) and the night-guard card, baseline band, three shapes, two siblings, project strip and false-alarm ledger (§3b).
- `windows.csv` — Parts 1–2's twelve provided fictional one-minute windows (Mix A) as data.
- `windows.py` — Part 1 §3c's read-only counting listing (12 windows; 75 knocks; 10 quiet windows holding 29; exactly 2 flagged — M06 at 27 and M11 at 19 — holding 46).
- `boards.md` — Part 2's boards B1–B3: a week of logins plotted with the three anomaly shapes, the project architecture in four stages, and the false-alarm ledger.
- `windows_ledger.py` — Part 2 §3e's counting listing (Part 1's outputs, plus: checking both flags costs 10 analyst-minutes; twenty false alarms cost 100).
- `firewall/project.md` — Part 3's two flagged minutes (§3a), the project-growth card (§3b), and the expected output (§3f: working code + the false-alarm count stated, not hidden).
- `packets.csv` — Part 3 §3c's sixteen provided fictional packets as data (port, protocol, timestamp).
- `firewall/engine.py` — Part 3 §3c's engine listing: three allowed (port, protocol) pairs, every decision logged (16 logged; 10 allowed; 6 blocked; P14 blocked — the pair decides, never the door alone).
- `mix-b.csv` — Part 3 §3d's second provided fictional hour (Mix B) as data.
- `firewall/rate_rule.py` — Part 3 §3d's rate-rule listing (Mix A 75 knocks, Mix B 69; 4 flags in all — 2 true flags, 2 false alarms; checking all flags costs 20 analyst-minutes, the false alarms 10).
- `firewall/two_lines.py` — Part 3 §3e's two-lines listing, run after `rate_rule.py` in the same session (it reuses its `mix_a` and `mix_b`): mean + 2 stdev line 18.52 flags [27, 19]; median + 5 MAD line 9.0 flags [27, 19, 18, 12].
- `tutorial/specimen-answers.md` — Part 4 §3a's flawed specimen answers (scored 4 of 12: verdict row 2 of 8, settling-evidence row 2 of 4).
- `tutorial/anomalies.md` — Part 4 §3b's four provided anomalies (A1–A4), the assessed exercise's data.
- `tutorial/model-key.md` — Part 4 §3c's model key (attack 2 — A1, A4; Tuesday 1 — A2; unsettleable 1 — A3; 12 of 12), revealed only after your own attempt.
- `tutorial/key.py` — Part 4 §3d's key listing (4 anomalies; checking all flags costs 20 analyst-minutes; marks available 8 verdict + 4 settling evidence = 12).
- `tutorial/tally.py` — Part 4 §3e's self-scoring tally (specimen 4, rewatch band; model 12, ready band; mixed 9, fix-the-gaps band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic counts and judges provided fictional simulator data from the defender's side; the door-knocking in the provided traffic is a count in a simulator log, never a method, and nothing here directs any action at any other person's or organisation's system.
