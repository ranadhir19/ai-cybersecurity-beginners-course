# Capstone 2 — Brief: Build the Judge, Read Its Errors (written brief)

Video 1 of 2 for the Module 2 capstone. The Walkthrough (video 2 of 2) reveals the reference run count by count and margin by margin — file your filing before you watch it or read `reference-key.md`.

## What this capstone is

Module 2 in one build:

- From CSB 2.01: detection as classification — features, labels, the two errors, and the threshold as a policy choice; the word-counting classifier and held-out discipline.
- From CSB 2.02: signatures giving way to behaviour, and detectors decaying as the adversary changes.
- From CSB 2.03: an alert becoming a written triage note a stranger could act on.
- From CSB 2.04: false alarms as a budget, counted and priced, never hidden.

Not judge specimens by hand, as Capstone 1 asked, but build the machine that judges, then stand behind its numbers in writing. The judge itself is deliberately small — the same word-counting learner from CSB 2.01 — because a small judge's failures are legible.

## The pack: what this folder gives you

- The corpus (`corpus.md`): twenty-four training messages (twelve lures, twelve wanted) and twelve held-out messages whose labels live only in the scoring run, sealed until your run is complete.
- The starter code (`classifier.py`): the word-counting classifier from the spam topic, unchanged in method, on this capstone's corpus.
- The deployment scenario card (`scenario.md`): the Fernbrook School office inbox, which prices the two errors.
- The filing template (`filing-template.md`), the demonstration river (`demonstration-river.md`), the flawed specimen filing (`flawed-specimen-filing.md`), and the published rubric (`exercises.md`).
- The reference run (`reference-key.md` and `walkthrough/`) is published only with the Walkthrough video, after your filing exists.

Read the whole scenario before you train anything. The scenario is not decoration. It decides what your numbers mean.

## The method: three questions, in order

1. **What did your judge do on mail it had never seen?** Not a percentage: four counts — lures blocked, lures delivered, wanted messages blocked, wanted messages delivered. A number that traces to no box does not belong in the filing.
2. **Which metric does the deployment scenario demand?** The scenario prices the two errors, and the headline metric is the one that watches the dearer error. Where a delivered lure is the expensive mistake, the lure catch rate leads, and accuracy is demoted to a supporting figure.
3. **What do the errors cost, and what would have caught them?** Name each mistaken message, price it in the scenario's own units, and name the evidence beyond words — sender authorisation, link destination, arrival pattern — that would have changed the verdict.

Build, choose, read. In that order, every time.

## The rules of the room

- **Scope:** every message is provided data, and your work stays in the sandbox. You send nothing, you test no real inbox, you probe nothing; the legality rule of this course has no exception for capstones: only systems you own, or systems you hold written permission to test, and this exercise needs neither, because the corpus is the whole world of the task.
- **The split is absolute:** the judge learns from the twenty-four training messages and is judged only on the twelve it never saw. A score earned on training messages is memory, not skill, and reporting it as your headline fails this capstone on honesty.
- **Traps:** the held-out pile was built with messages wearing the other side's clothes, in both directions. A calm message can be the lure. An alarming one can be honest. Confidence, yours or the judge's margin, settles nothing: both planted errors in this corpus are confident ones.

## How it is graded

Forty marks, four lenses at ten marks each: recognition and judgement; correct implementation; evaluation honesty; communication of findings. See `exercises.md` for the full marking table.

Bands: 36 or above, ready for Module 3. 28 to 35, fix the named gaps first. 27 or below, rework the module's tutorials and file again. The honesty rule overrides the bands: hide your false-alarm rate, or headline a training score, and the capstone fails on that lens regardless of its other marks.

## Filing

File four things, in the template (`filing-template.md`), in order: your build note; your four held-out counts, with the headline metric the scenario demanded; your metric defence, in the scenario's own prices; and your error analysis, one block per mistake. Give it one honest sitting, about two hours, and do not open the Walkthrough first.
