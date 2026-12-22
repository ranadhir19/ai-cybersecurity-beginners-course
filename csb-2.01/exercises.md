# CSB 2.01 — Exercises

## Part 1 formative check (answer in your notebook; guidance in the lesson)

Marking standard mirrored in Part 4: three scenarios — trade named correctly 2 each, cost asymmetry argued from the scenario 2 each — 12 total.

1. **Name the error.** "A gateway blocks a hospital's appointment reminders for a week. Nothing malicious was delivered. Was the defence working?" — *Guidance:* no — this is the false positive doing harm by itself (S5, S6). A defence that eats wanted mail gets switched off, and a switched-off defence stops nothing.
2. **Pick the feature.** "A lure's spelling is flawless and its logo is perfect, but the link's real destination is a look-alike address. Which feature accused it, and why is that feature expensive to fake?" — *Guidance:* the link destination (S4). The victim must land somewhere the thief controls, so the destination cannot be made both honest-looking and useful to the theft at no cost. The polished words cost nothing and accuse nothing.
3. **Set the line, in words.** "A one-person business receives about twenty messages a day, and one missed invoice can miss its rent. Its gateway offers cautious, balanced, or permissive. Which starting setting, and what is the trade in one sentence?" — *Guidance:* permissive-leaning (or balanced with the junk folder checked daily): at this volume the learner can eyeball the junk lane, while a single eaten invoice is the catastrophic error. The trade named: more lures reach the inbox, where the CSB 1.03 verification habit is the second line, in exchange for near-zero silently eaten mail.
4. **Read the count honestly.** "In the §3c table, the lying-link feature caught four of five spam messages and accused no wanted message. Is it a perfect feature?" — *Guidance:* no. It missed the charity appeal entirely (row 6), and ten teaching rows cannot prove a rate. Features accuse; the verdict weighs them together — and senders adapt.

## Part 2 formative check — "read the wall" (10 marks)

Part 4's marking mirrors this standard (three scenarios: trade named correctly 2 each, cost asymmetry argued from the scenario 2 each — 12 total).

1. **Read the wall (3 marks).** "A gateway's priced matrix shows 95 lures blocked, 5 delivered, 10 wanted blocked, 90 delivered. Which diagonal is the judge being right, and what are the two error counts?" — *Guidance:* the right-judgement diagonal is 95 blocked lures + 90 delivered wanted (1 for the diagonal, 1 per error count — 5 delivered lures, 10 blocked wanted). The errors sit on the other diagonal and are not interchangeable (W4).
2. **Price it (3 marks).** "At the board's unit costs — delivered lure 50, eaten wanted 20 — what is the error bill for the matrix in item 1, and which error contributes more?" — *Guidance:* 5 × 50 + 10 × 20 = 250 + 200 = 450 units (2 marks for the arithmetic); the delivered lures contribute more (250 against 200) despite being the smaller pile, because their price per mistake is higher (1 mark).
3. **Move the line (2 marks).** "The owner of the item 1 gateway moves the threshold to cautious. Name one error count that must fall and one that must rise — no numbers needed." — *Guidance:* delivered lures fall; blocked wanted rise (1 mark each). A setting that claims to reduce both is not a threshold move, it is a better model — a different claim, tested differently.
4. **Spot the missing context (2 marks).** "A vendor advertises a detector that is '99 percent accurate'. Name the two questions this board taught you to ask before that number means anything." — *Guidance:* what is the river's mix — how much of the traffic is actually hostile (1 mark); and what does each error cost in this deployment (1 mark).

## Part 3 formative check (10 marks)

1. **The drawer score (3 marks).** "Your judge scores 16 of 16 on its training messages and 8 of 10 on held-out messages. A colleague quotes the 16 of 16 as the judge's accuracy. In one or two sentences, what is wrong with that quote?" — *Guidance:* the training messages are the material the judge learned from, so the score measures memory, not judgement on unseen mail (2 marks); the honest headline is the held-out figure, 8 of 10 (1 mark).
2. **Name the errors (3 marks).** "In the held-out run, which test messages were the false negative and the false positive, and which mistake does each name describe?" — *Guidance:* T9 is the false negative — spam delivered (1 mark for the item, 1 for the meaning); T10 is the false positive — wanted mail blocked (1 mark).
3. **Confident and wrong (2 marks).** "T9's margin was −4.29 and T10's was +4.95. What does the size of those margins tell you, and why does it rule out 'the judge nearly got them right' as a reading?" — *Guidance:* large margins mean the judge was sure (1 mark); both errors were confident, because the word evidence genuinely pointed the wrong way — the failure is the evidence, not the closeness of the call (1 mark).
4. **The missing row (2 marks).** "Name one evidence row, beyond words, that a production gateway reads and this judge cannot, and say why that row is expensive for a lure to fake." — *Guidance:* sender authorisation (granted by the address's owner, not claimable by the sender) or the link's real destination (must be a place the sender controls for the theft to work) — 1 mark for the row, 1 for the cost reason.

## Part 4 assessed exercise (12 marks)

For each of the three deployment scenarios in `tutorial/scenarios.md`, set the decision threshold (cautious, balanced, or permissive) and defend the false-positive / false-negative trade you chose, in the scenario's own prices. Judge the flawed specimen (`tutorial/specimen-answers.md`) against the same table, self-score with `tutorial/tally.py`, and file the three defences with the Part 3 error reading. The model answers (`tutorial/model-answers.md`) are revealed only after your own attempt.

| Criterion | Marks | What earns them |
|---|---|---|
| Scenario A: trade named correctly | 2 | Permissive chosen (2). Any other setting (0). |
| Scenario A: cost asymmetry argued from the scenario | 2 | Both prices compared from Maya's working day (1); the callback habit named as what makes delivered lures the cheap error, and the silent failure of eaten invoices named (1). An asymmetry argued against the facts (lures declared dearer) earns 0. |
| Scenario B: trade named correctly | 2 | Cautious chosen (2). Any other setting (0). |
| Scenario B: cost asymmetry argued from the scenario | 2 | The forged-payment cost named (1); the hourly quarantine review named as what makes false positives cheap (1). Naming only the first half — the specimen's answer — earns 1. |
| Scenario C: trade named correctly | 2 | Balanced chosen (2). Any other setting (0). |
| Scenario C: cost asymmetry argued from the scenario | 2 | The equal prices (40 / 40) stated (1); the absence of a recovery machine on either side named — no callback habit, no quarantine rota (1). |

**Total 12.** Bands (from `tutorial/tally.py`): 10–12 ready — file it with your Part 3 error reading; 6–9 rewrite the weakest defence; 5 or below rewatch the part that price came from, then rewrite. Specimen application: A 0/0, B 0/1, C 2/0 — **total 3 of 12**. Model application: 2/2 on all six halves — **total 12 of 12**.

*Scope line (required):* the exercise concerns provided fictional scenarios only; it asks the learner to govern a defender's filter, and nothing in it directs any action at any other person's or organisation's system.
