# CSB 1.01 Part 2 — the reasoning behind the boards

## Board B1: the cost-accounting exercise (illustrative, never measured)

Board B1 shows shapes, not numbers. The reasoning the shapes summarise is a time-accounting exercise you can redo, stated here with its assumptions visible so it can be checked rather than believed. All figures are the course's own illustrative assumptions for a fictional composite lure, labelled as such wherever they appear — they are NOT market data, vendor statistics, or measurements of any real actor.

| Step | Before (skilled human alone) | After (human plus generative tools) |
|---|---|---|
| Gather public details about one fictional target | 45 minutes of reading and note-taking | 10 minutes of reading machine-gathered notes |
| Draft a personalised, believable message | 60 minutes of writing and revision | 5 minutes of drafting plus checking |
| Correct tone and errors | 30 minutes | Included in the checking above |
| **Illustrative total for one lure** | **135 minutes** | **15 minutes** |

Arithmetic check: 45 + 60 + 30 = 135; the after total is 10 + 5 = 15; the illustrative ratio is 135 divided by 15 = 9 — the fictional exercise models a ninefold fall in time for this one task.

The defender-side panel deliberately carries no equivalent table: triage judgement time is not modelled, because the board's point is that it did not collapse — inventing a tidy defender number would undercut the lesson's honesty claim. If you dispute the assumed minutes, you are doing the exercise correctly: the transferable skill is the accounting method (list the steps, price the human time, see which steps a machine absorbed), not the ratio.

## Board B5: the permission string, fully decoded

```
-rw-r--r--   the board's worked example
-rwxr-x---   the contrasting example (used in the formative check in exercises.md)
```

Character-by-character reading of the board example `-rw-r--r--`:

| Positions | Characters | Reading |
|---|---|---|
| 1 | `-` | Ordinary file (a `d` here would mean a folder / directory) |
| 2–4 (owner) | `r w -` | Owner may read and write (change); may not execute (run) |
| 5–7 (group) | `r - -` | Group members may read only |
| 8–10 (others) | `r - -` | Everyone else may read only |

Plain-words reading: "Ordinary file — owner may read and change, not run; group may read; everyone else may read."

The contrasting string `-rwxr-x---` reads: an ordinary file; owner may read, write and execute; group may read and execute but not write; everyone else may do none of the three.
