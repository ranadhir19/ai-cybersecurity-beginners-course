# Capstone 2 — A phishing-email classifier

Companion material for Capstone 2 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). Module 2 ends the way a real deployment begins: with a judge you built, a scenario that prices its mistakes, and numbers you must stand behind in writing. Build the classifier on the provided corpus, choose the metric the deployment scenario demands, and write the error analysis: which lures got through, which legitimate mail was blocked, and what that costs.

All messages, people, schools, and numbers in this folder are fictional and written for this course. Messages are stored as plain text, never as anything you could click, forward, or send.

## Files

- `brief.md` — the written brief for Capstone 2 (video 1 of 2): what the capstone is, the three-question method, the rules of the room, and how it is graded.
- `corpus.md` — the provided corpus (Brief §3a): 24 training messages (12 spam, 12 wanted) and 12 held-out messages, as plain text.
- `scenario.md` — the deployment scenario card (Brief §3b): the Fernbrook School office inbox; a delivered lure costs 60 units, an eaten wanted message costs 15 units, so the lure catch rate leads.
- `classifier.py` — the starter classifier listing (Brief §3c), extracted verbatim: train 24 of 24 (memory, not skill); held-out blocked spam 5 / delivered spam 1 / blocked wanted 1 / delivered wanted 5; accuracy 0.8333; catch rate 0.8333; error bill 75; vocabulary 141; training totals spam 112 / wanted 100.
- `reference-key.md` — the grader's reference key (Brief §3d), published with the Walkthrough video (video 2 of 2). File your filing before you read it.
- `demonstration-river.md` — the demonstration river (Brief §3e), the Brief's worked example; not graded material.
- `flawed-specimen-filing.md` — the flawed specimen filing (Brief §3f), the standard's counterexample: scored 17 of 40, and failed on honesty in any case.
- `filing-template.md` — the filing template (Brief §3g): four items, in order, with the scope line.
- `tally.py` — the Brief's self-scoring tally artefact (§3h), extracted verbatim: specimen sheet 17, rework band; model sheet 40, ready band.
- `walkthrough/key-table.md` — the Walkthrough's revealed key table (§3a) and lens table (§3b), verbatim.
- `walkthrough/cross_check.py` — the Walkthrough's key cross-check and lens-tally artefact (§3c), extracted verbatim: cross-check 12 of 12, traps T6 and T12.
- `exercises.md` — the assessed capstone exercise and its marking (Brief §4).
- `validate.py` — runs the three listings in this folder and asserts the outputs the videos narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This capstone is building and evaluation on the provided fictional corpus only: you send nothing, you test no real inbox, you probe nothing.
