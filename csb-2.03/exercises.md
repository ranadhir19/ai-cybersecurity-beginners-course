# CSB 2.03 — Exercises

## Part 1

## 4. Formative check (Part 1's exercise element; the assessed exercise is Part 4)

Four moments, answered in the learner's notebook; answer guidance is given on screen after a pause, and Part 4's marking mirrors this standard (order respects severity × confidence 4, first actions concrete 3, the deferred alerts named with reasons 3 — 10 total).

1. **Separate the axes (Part 4's order standard in miniature).** "An alert warns that a whole finance mailbox may be exposed, but the only evidence is one odd sign-in the owner might explain. Severity, confidence, and your first move?" — *Guidance:* severity high, confidence low, first move check first (S4, S5): fetch the settling fact on a channel you chose before either panic or closure. Severity is not confidence (Planning §14 misconception, tested head-on).
2. **Write the first action, concretely.** "Your top alert reads: server sensor, severity five, confidence high. 'Investigate it' earns nothing here. Write the first action you would actually take in the first five minutes, in one sentence." — *Guidance:* a concrete, checkable action in the S6 shape — name what is read, compared, contacted, or contained, and by when (for example: compare the server's normal pattern, then contact its owner on a known number while the sessions stay untouched). Vague verbs score as Part 4 scores them: first actions must be concrete (3 of its 10 marks).
3. **Name what you defer, with its reason.** "Your hour holds three alerts you cannot reach. A colleague says to simply leave them off your list. What does this course require instead?" — *Guidance:* deferred alerts are named, with the reason each one waits and the condition that would promote it (S2's no-silent-disappearance promise; S7's fatigue lesson). An unnamed deferral is a disappearance; Part 4 gives this 3 of its 10 marks.
4. **The AI's signature.** "Overnight, a helpful tool enriches forty alerts, summarises each ticket, drafts every triage note, and closes twelve tickets by itself before the morning shift arrives. Which parts of that night were its job, and which were not?" — *Guidance:* enriching, summarising, and drafting are its job (S9); closing was not — a human reads, decides, and signs, because a signature means somebody is answerable. "The AI closes tickets" (Planning §14 misconception, tested head-on). The same item tests the third misconception by implication: forty well-drafted alerts did not make the firm safer by count alone — more alerts is not more security (S7).

## Part 2

## 4. Formative check (Part 2's exercise element; the assessed exercise is Part 4)

Four moments, answered in the learner's notebook; answer guidance is given on screen after a pause, and Part 4's marking mirrors this standard (order respects severity × confidence 4, first actions concrete 3, the deferred alerts named with reasons 3 — 10 total).

1. **Separate the axes on the board (3 marks).** "An alert's severity is five and its confidence is low, and a colleague moves it to the top of the queue 'because five is five'. Which board answers them, and what is the alert's actual first job?" — *Guidance:* B2 (W4, W5). Severity five with confidence below high is check first, not act now: the first job is fetching the settling fact urgently. Severity is not confidence (Planning §14 misconception, tested head-on); a single loud number orders nothing.
2. **Place the pin and name the move (3 marks).** "Place this provided alert on B2: server sensor, severity five, confidence medium. Name its quadrant and the first move that quadrant prescribes." — *Guidance:* this is A6 from the §3e table: check first (W5). The first move is one concrete settling fact fetched on a channel the analyst chooses — not containment, not closure, and not an hour of staring (Part 4's concrete-first-actions standard in miniature).
3. **Read the empty field (2 marks).** "On B1, one field is drawn empty. Which field, and why is its emptiness the most useful line on the board?" — *Guidance:* the settling fact (W3). It names the single fact that would move the alert a whole quadrant, so it converts an argument about the verdict into one fetchable question; an alert whose settling fact nobody can name is an alert nobody has actually read.
4. **Test the misconceptions (2 marks).** "A colleague says two things: doubling the sensors doubles the security, and overnight the AI can close the quiet tickets itself so the morning starts clean. Answer each in one sentence, from the boards." — *Guidance:* more alerts is not more security — a queue nobody can read buries the real alert and fatigue does the attacker's work for free; tuning and retiring decision-less alerts is the defence (W7, B3 stop 5; Planning §14 misconception, tested head-on). And the AI drafts, humans sign: enrichment and drafting are its stops on B3, closure is not, because a signature means somebody is answerable (W7; Planning §14 misconception, tested head-on).

## Part 3

## 4. Formative check (Part 3's exercise element; the assessed exercise is Part 4)

Four moments, answered in the learner's notebook; answer guidance is given on screen after a pause, and Part 4's marking mirrors this standard (order respects severity × confidence 4, first actions concrete 3, the deferred alerts named with reasons 3 — 10 total). This check is marked out of 10.

1. **Why the two fives part company (3 marks).** "Q01 and Q02 both score severity five. State each one's quadrant and the single fact that separates them." — *Guidance:* Q01 is act now, Q02 is check first (1 mark); the separating fact is confidence — Q01's evidence agrees from three directions including the owner's denial, Q02 rests on one sensor's word (1 mark); therefore Q01's first move is containment while Q02's is fetching its settling fact, and swapping those moves would be wrong in both directions (1 mark) — C1/C3 (Planning §14 misconception "severity = confidence", tested head-on).
2. **Spot the mood, write the action (3 marks).** "A draft annotation for Q03 reads 'investigate the email thoroughly'. Rewrite it to this course's standard, and say what the standard is." — *Guidance:* a concrete rewrite in the §3d shape — pull the message from all 30 inboxes and ask, through a channel the message did not supply, whether its link was used (2 marks); the standard: a first action names a step somebody can be watched doing, with its object and, where it matters, its channel (1 mark) — C5.
3. **The tail is not a bin (2 marks).** "A colleague sorts the queue and quietly drops Q07 and Q12 as 'obvious noise', saving the team a ticket. Name the two things wrong with that, in this course's terms." — *Guidance:* the SOC's promise is that no alert disappears silently — a deferral must be named, with its reason and its promotion condition (1 mark); and the two flags are one knock, so the honest saving is the written merge into one ticket, not the deletion of both (1 mark) — C6 (Planning §14 misconception "more alerts = more security" answered from the other side: fewer tickets by deletion is not more security either).
4. **Who signs (2 marks).** "Overnight software sorts the queue, annotates every alert, and drafts all three notes — then files them as closed. Which of those four acts were its to do, and which was not?" — *Guidance:* sorting, annotating, and drafting are its acts (1 mark); filing as closed was not — a human reads the note against the evidence, corrects it, and signs, because the signature means somebody is answerable (1 mark) — C7 (Planning §14 misconception "the AI closes tickets", tested head-on).

## Part 4

## 4. The assessed exercise and its marking (per Planning §14, verbatim in scope)

**The exercise (paused window in T8; also the repo exercise):** given the queue of twelve provided alerts in §3b and one analyst-hour, choose your order and defend it: place every alert by the quadrant rule, write a concrete first action for the head of the queue and the settling fact for every check-first alert, and name every alert you defer, with its reason and its promotion condition. Then self-score against this table, and file the ordered queue with the Part 3 triage notes.

| Criterion | Marks | What earns them |
|---|---|---|
| Order respects severity × confidence | 4 | Quadrants correct for all twelve alerts under the Part 2 rule (2); inside-quadrant order follows severity, then confidence, then alert number, so the two severity-five act-now alerts precede the severity-four, and the medium-confidence check-first alert precedes the low-confidence one (2). An order by severity alone caps this row at 1 — the specimen's answer — however tidy it looks. |
| First actions concrete | 3 | The act-now three each carry a concrete first action with a watchable verb, its object, and where it matters its channel (1 per alert, in the §3e shape). "Investigate", "monitor", and "look into it" earn nothing for the alert they annotate. |
| The deferred alerts named with reasons | 3 | Every routine and watch alert is named, with its reason for waiting (1); every watch alert carries its promotion condition — what would move it, and who would notice (1); duplicates are merged in writing into one ticket, the merged alert named on its own line, never deleted (1). An unnamed deferral earns nothing in this row — the specimen's answer. |

**Total 10.** Bands (from §3f): 9–10 ready; 5–8 fix the gaps; 4 or below rewatch the source parts and rewrite. *Scope line (required):* the exercise concerns provided fictional alert data only; it asks the learner to order and defend triage decisions from the defender's side, and nothing in it directs any action at any other person's or organisation's system.

**Misconceptions pre-empted in this part (per Planning §14):** "severity = confidence" — answered head-on in T7 and priced into the order row (a severity-only order caps at 1 of 4; R01 and R04, both severity five, part company on confidence alone); "more alerts = more security" — answered in T7 from the merge (two flags on one message are one knock; merging in writing frees attention without losing a fact, and an order that chases duplicates as separate emergencies cannot earn full order marks); "the AI closes tickets" (it drafts, humans sign) — answered in T7 (sorting, enriching, and drafting are the tool's acts; deciding and signing are not, and a submission that files any alert as closed on a draft's authority alone earns no deferred-row credit for that alert). All three are tested head-on, not merely mentioned.

---

