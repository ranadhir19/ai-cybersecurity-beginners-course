# CSB 3.01 — Data hygiene, privacy and shadow AI

Companion material for Topic 3.01 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). A paste is a sending, so sort before you send. This topic teaches the paste-as-sending fact through three fictional leak-through-helpfulness incidents, retention and training use in plain terms, the three-tier classification (public / check-first / never-paste), shadow AI and the sanctioned-alternative response, a guided audit-and-rewrite lab over six provided fictional prompts, and an assessed exercise: the learner's own data rules — never-paste list, check-first list with a named checker, free list, and the shadow-AI route.

All people, workplaces, documents and values in this folder are fictional and written for this course. The phone numbers use the reserved fictional 555 range, the email addresses use the examplemail.com teaching domain, and the password and key in Sample F are labelled demo values invented for the lab — not credentials for any system. Nothing here touches a real system: every listing works on provided fictional material only, and data hygiene is taught from the defender's side.

## Files

- `specimens.md` — Part 1's cold-open specimen (§3a: Maya's screenshot, with the customer list along its edge) and the incidents card, paste journey, frame board, three-tier board, shadow-AI card, sanctioned channel and habits checklist (§3b).
- `paste-items.csv` — Part 1's nine provided fictional paste items as data (3 public / 3 check-first / 3 never-paste).
- `paste_items.py` — Part 1 §3c's read-only counting listing (9 items; 3 public, 3 check-first, 3 never-paste; the never-paste list is the customer list extract, the staff rota with phone numbers and medical notes, and the six application letters).
- `boards.md` — Part 2's boards B1–B3: one paste followed through a provider's pipeline in six steps, the three tiers drawn on twelve document types, and shadow AI as water finding cracks with the sanctioned channel as the fix.
- `document-types.csv` — Part 2's twelve provided fictional document types as data (4 public / 4 check-first / 4 never-paste).
- `document_types.py` — Part 2 §3e's read-only counting listing (12 items; 4 in each tier; the never-paste list adds the password and key list to Part 1's three).
- `audit/prompts.md` — Part 3's cold-open specimen (§3a), the three-pass and three-limits cards (§3b), the before/after pairs (§3e), and the expected output (§3f: one pair per sample, with the leak named on each pair).
- `audit/audit.py` — Part 3 §3c's audit listing: six pattern hunters over six provided fictional prompts (A 4 patterns, B 4, C 2, D 0, E 0, F 2; 6 samples audited, 12 leak patterns in total). A zero means no known shape was found — it never means safe.
- `audit/redaction.py` — Part 3 §3d's redaction listing, run after `audit.py` in the same session (it reuses its `samples`): A, B, C and F REWRITTEN with placeholders where the people were; D and E UNCHANGED.
- `tutorial/specimen-rules.md` — Part 4 §3a's flawed specimen data rules (scored 2 of 10: concrete 1 of 4, checker 0 of 3, route 1 of 3).
- `tutorial/exercise-prompts.md` — Part 4 §3b's exercise prompts (the paused window's board, with its scope line).
- `tutorial/model-rules.md` — Part 4 §3c's model rules (14 entries: 6 never-paste / 4 check-first / 4 free; named checker Helen Ward; the two-line shadow-AI route; 10 of 10), revealed only after your own attempt.
- `tutorial/key.py` — Part 4 §3d's key listing (never-paste 6, check-first 4, free 4, 14 in total; route cases covered 2; marks available 4 concrete + 3 checker + 3 route = 10).
- `tutorial/tally.py` — Part 4 §3e's self-scoring tally (specimen 2, rewatch band; model 10, ready band; mixed 7, fix-the-gaps band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic audits and rewrites provided fictional prompts and writes defensive data-handling rules for the learner's own work; nothing here directs any action at any other person's or organisation's system or data. Write no real secret, no real password, and no real customer's name on your rules page: the rules name kinds of material, never the material itself.
