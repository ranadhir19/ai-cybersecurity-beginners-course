# CSB 2.01 Part 3 §3f — Expected output: the written error reading

Planning §14: accuracy plus a written error reading — raw accuracy alone fails.

The learner's error reading, one three-line block per mistake:

> **Mistake 1 — T9.** Verdict: delivered (wanted). Truth: spam. Evidence that would have changed it: [the row, beyond words, the learner names — e.g. sender authorisation or link destination — and why it argues against this message.]
> **Mistake 2 — T10.** Verdict: blocked (spam). Truth: wanted. Evidence that would have changed it: [same form.]
> **Headline, stated honestly:** held-out accuracy [figure] on 10 unseen messages; training score not quoted as skill; error bill [figure] at the declared teaching costs.

For reference, the run in `classifier.py` gives: held-out accuracy 0.8 on the 10 unseen messages; error bill 70 units (50 per delivered lure, 20 per eaten wanted); training score 16 of 16, which is memory, not skill.
