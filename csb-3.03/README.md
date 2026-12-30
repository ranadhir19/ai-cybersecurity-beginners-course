# CSB 3.03 — Securing your own small AI app

Companion material for Topic 3.03 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). An access key is a password for your account: whoever holds it can spend as you and call as you. This topic works one fictional scraped-key story end to end, draws the honest five-threat picture for a small app (leaked key, cost runaway, open endpoint, secrets in the logs, late discovery), pins each beginner control to the threat it answers — server-side keys in environment variables, a rate limit, an allowlist, safe logging, and a spend alert — hardens a provided demo app in a sandbox until the provided abuse probes pass, and sets an assessed exercise: run the provided eight-check pre-launch checklist and file every failed check as an issue, located, severity-ordered, and carrying its proposed fix.

All people, workplaces, prompts and values in this folder are fictional and written for this course. The only key ever shown is a plainly fake placeholder (`DEMO-KEY-0000`, as data only) that spends nothing and opens nothing. The demo app has no network, no real service and no real users, and the probes are provided fictional callers run against that demo. Nothing here touches a real system: every listing works on provided fictional material only, and every control taught protects the learner's own app and account.

## Files

- `specimens.md` — Part 1's cold-open specimen (§3a: Nia's shared page and its masked key line, judged in S3) and the story and concept cards (§3b).
- `findings.csv` — Part 1 §3c's eight provided fictional findings as data (critical 2, high 3, medium 2, low 1; the critical pair F1/F2 is one secret in two places).
- `findings.py` — Part 1 §3c's read-only counting listing (8 findings tabled; critical 2, high 3, medium 2, low 1; in the logs 2; critical findings F1 and F2).
- `boards.md` — Part 2's boards as provided tables: B1's ranked threat picture (§3a), B2's request path in 6 steps (§3b), and the five control pins (§3c).
- `pins.py` — Part 2 §3d's read-only listing (5 threats ranked T1–T5 with ranks 1–5 in order; 5 pins at path steps 2–6; every threat pinned exactly once; pin control matches threat control).
- `demo-app/harden_demo.py` — Part 3's lab listing, copied verbatim from the verified lab record: the provided demo app as found (7 of 7 probe calls accepted, 7 log lines containing the key, 7 storing a full prompt) and hardened (9 probes, 7 answered, 1 allowlist refusal, 1 rate-limit refusal, 0 log lines containing the key, 0 storing a full prompt; per-caller counts Nia 1 / Sam 5 / Priya 1). The spend alert is deliberately not a code repair: it lives in the provider's account settings, and Part 4's checklist asks for it separately.
- `demo-app/transcripts.md` — Part 3's two listings with their verified outputs (§3b, §3c), the before/after comparison that is the lab's expected output (§3d), and the learner's run sheet (§3e).
- `tutorial/checklist.md` — Part 4 §3a's flawed specimen filing (the fictional learner Jonas, scored 2 of 10) and §3b's provided pre-launch checklist: eight checks K1–K8 mapping 1:1 to Part 1's findings F1–F8, each naming where to look and the fix a filed issue must propose.
- `tutorial/key.md` — Part 4 §3d's model filing, revealed only after your own attempt (eight issues in severity order, each located and carrying its fix, scored 10 of 10), with the §3e self-scoring tally and §3f expected output.
- `tutorial/prelaunch_checklist.py` — Part 4 §3c's checklist listing, copied verbatim from the verified lab record (8 checks, 8 findings to file, filing order F1–F8, account-settings findings F4 only, log findings F6/F7; tally Jonas 2 rewatch / model 10 ready / mixed 7 fix-the-gaps).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic judges provided fictional findings, traces a fictional request path, hardens a demo app you own in a sandbox, and runs a checklist over provided material or your own project; nothing here directs any action at any other person's or organisation's key, repository, app, or system.
