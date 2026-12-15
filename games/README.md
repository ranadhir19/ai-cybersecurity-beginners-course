# Chapter Shifts — scenario packs

This folder holds the scenario packs for **Chapter Shifts**, the
chapter-game companion to this course. A pack is pure data: the game
engine (in the separate `chapter-shifts` app) renders any conforming
pack, so a new chapter game is a new JSON file here — never a code
change in the course repo.

## Packs

- `csb-1.02.json` — CSB 1.02, Passwords, passkeys and MFA in the AI
  era. "Tuesday at the Desk": a ten-alert shift at a fictional
  40-person accountancy firm, five attacks, four ordinary events that
  must be passed cleanly, and one policy decision that pre-fills the
  chapter's playbook exercise.

## Pack rules (enforced by the validator)

- Every beat is tagged to at least one chapter objective, and together
  the beats cover every objective of the chapter.
- Each beat carries an evidence tray; every item has a cost in
  shift-minutes and a diagnostic value. Decisions are locked in the
  engine until at least one item is open.
- Actions are graded best / defensible / harmful with matching scores
  (1.0 / 0.5 / 0.0) and exactly one best action per beat.
- A harmful or defensible call may set a flag that a later beat
  consumes as a conditional variant (a seeded consequence). The
  validator checks flags are produced before they are consumed and
  that no link dangles in either direction.
- Between 30% and 55% of the decidable beats on every consequence path
  are benign: telling attacks from ordinary life is the skill.
- The investigation budget must bind (opening everything costs more
  than the budget) while the decisive evidence and one look per beat
  stay affordable on every path.
- Real-world case cards are short, factual and carry a source link.
  Everything else — firm, people, messages, specimens — is original
  fiction, written for this course.

## Validate a pack

```bash
python3 games/validate_packs.py games/csb-1.02.json
```

Exit 0 and a PASS line mean the pack conforms. Run it before every
pack commit.
