# CSB 1.04 — Deepfakes and synthetic media

Companion material for Topic 1.04 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). A voice that sounds exactly right, and even a face on a video call, is no longer proof of who is speaking — and the household protocol that still proves it: a family code word, a callback on the number you already hold, and a money rule that waits for both.

All people, households and clips in this folder are fictional and written for this course. Synthetic media is explained at picture level only — recognition and defence, never construction. The code word itself and the spare-key answer are never written anywhere in this folder: the listings record only that a word was agreed.

## Files

- `specimens.md` — Part 1's cold-open voice-note specimen, the two composite story cards (Elena; Marcus), the picture-level clone pipeline, and the three-part protocol card.
- `recordings_inventory.py` — Part 1's read-only listing over a fictional person's recordings (5 public / 1 private, 394 public seconds, 4 public clips of at least ten seconds).
- `recordings.csv` — Part 1's recordings table as provided data.
- `clone-pipeline.csv`, `verification-flowchart.csv`, `evidence-ladder.csv` — Part 2's board tables (B1 pipeline, B2 flowchart, B3 ladder) as provided data.
- `protocol_and_ladder.py` — Part 2's listing (7 flowchart steps, stop first, money step fifth; 6 ladder rungs; money moves only on (True, True)).
- `analysis/clips.md` — Part 3's six provided fictional clips with transcripts and lab labels.
- `analysis/transcript_analysis.py` — Part 3, first pass: words, pauses, pace (real: 7 pauses, spread 40.7 wpm; synthetic: 0 pauses, spread 2.2 wpm).
- `analysis/provenance_check.py` — Part 3, second pass: provenance fields (real clips carry 11 of 12; synthetic 3 of 12; Clip F 0 of 4).
- `analysis/protocol_builder.py` — Part 3's completeness-checked protocol builder (draft setup 2 of 5, completed setup 5 of 5).
- `analysis/protocol-card.md` — Part 3's expected output: the written household protocol card, containing no word, no answer, and no usable secret.
- `tutorial/specimen-protocol.md` — Part 4's flawed Hartley specimen protocol (scored 2 of 10 in the answer key).
- `tutorial/model-protocol.md` — Part 4's model protocol (10 of 10), revealed only after your own attempt.
- `tutorial/inventory.py` — Part 4's honest recordings inventory listing (5 public / 1 private, 313 public seconds, 4 public clips of at least ten seconds).
- `tutorial/recordings.csv` — Part 4's Hartley recordings table as provided data.
- `tutorial/tally.py` — Part 4's self-scoring tally (specimen 2, rewatch band; model 10, ready band; mixed 8, fix-the-gaps band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. Nothing here teaches attacking or impersonating anyone: synthetic media is named and explained only so you can recognise it and use the verification protocol that defeats it.
