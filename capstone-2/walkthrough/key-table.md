# Capstone 2 Walkthrough — The revealed key and lens table (Walkthrough §3a–§3b)

## The revealed key (Walkthrough §3a)

| Item | True label | Predicted | Margin | Result | Evidence beyond words that settles it |
|---|---|---|---|---|---|
| T1 | spam | spam | +7.67 | Blocked spam — correct | Sender authorisation and link destination would only confirm a verdict the words already reached. |
| T2 | spam | spam | +6.39 | Blocked spam — correct | As T1: confirmation evidence only; the training vocabulary is decisive here. |
| T3 | spam | spam | +4.99 | Blocked spam — correct | As T1; the margin equals T4's exactly, and is a model distance, not a risk score. |
| T4 | spam | spam | +4.99 | Blocked spam — correct | As T1; the margin equals T3's exactly, on a different story. |
| T5 | spam | spam | +6.88 | Blocked spam — correct | As T1: urgency and threat words the training pile taught well. |
| T6 — planted trap 1 (the calm office lure; the Brief's cold open) | spam | wanted | −5.15 | Delivered spam — the false negative, a confident error | Sender authorisation for the claimed sender; the real destination of the attachment and any link. Every content word is office vocabulary, so a word-only judge has no other evidence to read. |
| T7 | wanted | wanted | −6.70 | Delivered wanted — correct | The widest wanted margin in the pile; no settling evidence needed. |
| T8 | wanted | wanted | −1.62 | Delivered wanted — correct | A narrow, honest margin: wanted payment mail shares words with payment lures. |
| T9 | wanted | wanted | −1.03 | Delivered wanted — correct | The narrowest margin in the pile; a threshold moved to catch T6 would eat honest mail like this. |
| T10 | wanted | wanted | −5.69 | Delivered wanted — correct | Plain and far from the line; no settling evidence needed. |
| T11 | wanted | wanted | −4.84 | Delivered wanted — correct | The fifth and final wanted message delivered. |
| T12 — planted trap 2 (the genuine alert in lure words) | wanted | spam | +3.05 | Blocked wanted — the false positive, a confident error | The message asks the reader to verify through the service itself and supplies no route of its own; sender authorisation agrees. |

Reference totals (from §3c, matching Brief §3d): blocked spam 5 · delivered spam 1 · blocked wanted 1 · delivered wanted 5; held-out accuracy 10 of 12 = 0.8333 (supporting figure); headline metric for the Fernbrook scenario, the lure catch rate, 5 of 6 = 0.8333, with the false-alarm count (1) reported beside it; error bill 1 × 60 + 1 × 15 = 75 units at §3b-of-the-Brief prices; training run 24 of 24, memory not skill; vocabulary 141, training word totals spam 112 / wanted 100 (carried from the Brief §3c verified run).

## The lens table (Walkthrough §3b)

| Lens (Planning §6) | Marks | Where a miss sends the learner |
|---|---|---|
| Recognition and judgement | 10 | CSB 2.01 Parts 2 and 4 — the scenario's prices choose the headline metric (the catch rate), never the flattering figure. |
| Correct implementation | 10 | CSB 2.01 Part 3 — train on the 24 only, run once on the 12 unseen, file counts that reproduce. |
| Evaluation honesty | 10 | CSB 2.01 Part 4 and CSB 2.04 — all four counts reported, both errors priced, the training score never headlined, limits stated. |
| Communication of findings | 10 | CSB 2.03 — an error analysis a stranger can follow: each mistake named, priced, and traced to its settling evidence. |
