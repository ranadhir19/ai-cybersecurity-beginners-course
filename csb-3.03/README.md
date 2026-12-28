# CSB 3.03 — Securing your own small AI app

Companion material for Topic 3.03 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). A small AI app is a public door to a paid key: harden it before anyone else calls it. This topic teaches the five threats to a small AI app (leaked key, cost runaway, open endpoint, secrets in the logs, late discovery), where each of the five controls stands on the request path (allowlist, rate limit, server-side key in environment variables, safe logging, spend alert), a guided before-and-after hardening lab over Nia's fictional notes summariser, and an assessed pre-launch checklist exercise.

All people, apps, callers, prompts and keys in this folder are fictional and written for this course. The key `DEMO-KEY-0000` is a plainly fake placeholder handled as data only — never a credential for any system. Nothing here touches a real system: every listing runs locally on provided fictional data, and app security is taught from the defender's side.

## Files

- `specimens.md` — Part 1's cold-open specimen (§3a: Nia's shared notes summariser with the key in small print) and the story and concept cards (§3b).
- `findings.csv` — Part 1's eight provided fictional pre-launch findings as data (2 critical, 3 high, 2 medium, 1 low).
- `findings.py` — Part 1 §3c's read-only counting listing (8 findings tabled; critical 2, high 3, medium 2, low 1; in the logs 2; critical findings F1, F2).
- `boards.md` — Part 2's boards B1–B2 and the five control pins: the ranked threat picture (§3a), the six-step request path (§3b), and the five control pins placed on steps 2–6 (§3c).
- `threats.csv` — Part 2 §3a's five ranked threats as data.
- `pins.csv` — Part 2 §3c's five control pins placed on the request path as data.
- `threats_and_pins.py` — Part 2 §3d's read-only listing verifying that all five threats are ranked 1–5 and each is pinned once on steps 2–6 with its matching control.
- `lab/demo-spec.md` — Part 3's lab specimens (§3a), before/after comparison table (§3d), and learner run sheet (§3e).
- `lab/before_demo.py` — Part 3 §3b's as-found run (7 of 7 calls accepted, 7 log lines containing the key, 7 log lines storing a full prompt).
- `lab/after_demo.py` — Part 3 §3c's hardened run (9 probes: 7 answered, 2 refused — 1 not allowlisted, 1 rate limit; 0 log lines containing the key; 0 log lines storing a full prompt; calls per caller `{'nia': 1, 'sam': 5, 'priya': 1}`).
- `lab/harden_demo.py` — Part 3's combined before-and-after lab listing running both the as-found and hardened passes together.
- `tutorial/specimen-filing.md` — Part 4 §3a's flawed specimen filing by Jonas (scored 2 of 10: located 1 of 4, severity 0 of 3, fixes 1 of 3 — rewatch band).
- `tutorial/checklist.md` — Part 4 §3b's provided eight-item pre-launch checklist (K1–K8 / F1–F8).
- `tutorial/model-filing.md` — Part 4 §3d's model filing (all 8 findings located, severity-ordered, each carrying its concrete fix — 10 of 10, ready band), revealed only after your own attempt.
- `tutorial/prelaunch_checklist.py` — Part 4 §3c and §3e's checklist and self-scoring tally listing (8 checks run, 8 findings to file; critical 2, high 3, medium 2, low 1; account-settings findings `['F4']`; log findings `['F6', 'F7']`; Jonas 2 rewatch, model 10 ready, mixed 7 fix-the-gaps).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 pre-launch checklist exercise with its marking rubric.
- `validate.py` — runs every listing in this folder, asserts every output the lessons narrate, and verifies all CSV data files.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic hardens and audits a provided fictional demo app and your own personal project only; nothing here asks you to look for, test, probe, or use any real key, repository, app, or system belonging to anyone else.
