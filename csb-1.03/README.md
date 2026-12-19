# CSB 1.03 — Phishing and social engineering, upgraded

Companion material for Topic 1.03 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). AI-written lures with perfect grammar, spear phishing assembled from public profiles, pretexting and urgency as the real payload — and the verification habit that defeats all of it: stop, leave the message's own channel, and verify through a channel you chose.

All institutions, people and domains in this folder are fictional and written for this course; every domain uses the reserved `.example` suffix. Specimens are stored as plain text and are never to be clicked, opened or replied to.

## Files

- `specimens.md` — the cold-open Harbourview specimen, the fictional Daniel footprint (Part 1), the annotated Daniel/Priya lure, the footprint map and the verification flowchart tables (Part 2), and the three dissection specimens with headers (Part 3).
- `inspect_links.py` — Part 1's read-only link-inspection listing over four provided specimens (4 specimens, exactly 2 mismatches).
- `lure-margin.csv`, `footprint-map.csv`, `verification-flowchart.csv` — Part 2's board tables as provided data.
- `annotation_coverage.py` — Part 2's coverage listing (5 lines annotated, every lever used, 3 public lines traced to L1/L2/L3).
- `dissection/link_inspection.py` — Part 3, first pass: display versus destination (Specimen 1 MISMATCH, Specimen 2 MISMATCH, Specimen 3 no link).
- `dissection/header_alignment.py` — Part 3, second pass: header alignment (Specimen 1 DISAGREE, Specimens 2–3 AGREE).
- `dissection/checklist_builder.py` — Part 3, third pass: builds the six-flag personal red-flag checklist from the recorded findings.
- `dissection/dissection-template.md` — the expected output shape: per specimen, link verdict, header verdict, and every tell cited by line.
- `tutorial/messages.md` — Part 4's ten provided messages to judge before seeing the key.
- `tutorial/answer-key.md` — Part 4's published answer key (7 phishing, 3 no attack). Read it only after your own attempt.
- `tutorial/tally.py` — Part 4's self-scoring tally (perfect sheet 30, ready band; mixed sheet 21, reread band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. Nothing here teaches attacking anyone: attack methods are named and explained only so you can recognise them and use the verification habit that defeats them.
