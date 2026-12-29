# CSB 3.02 — Exercises

## Part 1

**Before Part 2 — judge the reading (about 10 minutes, provided material only):**

1. A friend says: "My assistant is safe — I told it in its settings never to follow instructions from web pages." Name the one-channel reason this helps but cannot settle the matter, in two sentences at most.
2. An assistant asked to summarise a fetched report suddenly proposes emailing the report to an outside address. Name the fingerprint, and the fence that should catch it.
3. Of these three, which is indirect injection: (a) you paste a block ordering the assistant to ignore its instructions; (b) a calendar invitation your assistant reads contains an order addressed to it; (c) a manual tells a human to press a button.
4. Your small assistant can see your whole mailbox but only ever needs your ordering folder. State the builder defence this violates and what a believed planted paragraph could win because of it.

*Answer guidance (held back until the learner has answered):* (1) The setting is words in the same stream as the planted paragraph; the paragraph can argue with it or claim an exception, and the assistant is weighing words against words — a nudge, not a wall. (2) A sudden scope change from reading to sending is the injection fingerprint; confirmation before actions — a human shown the real recipient and content — is the fence. (3) (b): the order arrives inside material the assistant reads, written by a third party; (a) is direct, (c) addresses a human and is not injection at all. (4) Least privilege; the extra access is a prize — here, everything in the mailbox a planted paragraph could ask to have sent, read or deleted, far beyond the ordering task.

*Marking (formative, self-marked):* one-channel reason stated as same-stream, not "the assistant might disobey" (3); fingerprint and the confirmation fence both named (3); (b) chosen with the direct/indirect distinction stated (2); least privilege named with the concrete prize stated (2) = 10. Scope line (required): judgement of provided fictional material and the learner's own arrangements only; nothing asks the learner to test, probe, or plant anything in any real system, page, or assistant.

## Part 2

**Before Part 3 — read the wall (about 10 minutes, judgement only, provided material only):**

Answer from the two drawings, in your own words:

1. A colleague pastes a supplier's terms document into their assistant and the assistant suddenly offers to email the supplier its full customer file. Trace the flow on B1: which flow is it, how many steps, and at which step did the planted order cross in?
2. On B2, a friend says: "My assistant colour-codes my words and web words, so it can always tell them apart." Name the board's honesty note that answers this, in one sentence.
3. Which pin answers this failure: an assistant that only ever summarises invoices was tricked into trying to pay one. Name the pin, where it sits, and what it would have done at the boundary.
4. On B1, state the one structural difference between the two flows that makes indirect injection the harder one to blame on the user, in one sentence.

*Answer guidance (held back until the learner has answered, in the Part 1 pattern):* (1) The indirect flow, six steps: the order was planted in material written by a third party (I1), waited in the document (I2), was handed over by an innocent request (I3), and crossed in at I4, indistinguishable in the stream; the weighing is I5 and the offered email is I6 reaching for the action. (2) The colours are for us — inside the stream there are no colours, and no sentence carries a stamp saying who may give orders; any colour-coding a tool shows is the builder's label applied at the door (pin P3), not a property the words arrive with. (3) Pin P2, confirmation before actions, sitting on the boundary line itself: paying is a world-touching action, so the payment would have stopped at the line until a human, shown the real recipient and amount, said yes — the believed paragraph reaches the line and no further. (4) In the indirect flow the user's only act is an ordinary, innocent request to read material someone else booby-trapped — the attacker never touches the keyboard, so there is no careless user in the flow to blame.

*Marking (formative, self-marked against the guidance):* indirect flow named with the crossing step I4 identified (3); the no-stamps honesty note stated, not "the colours might fail" (2); pin P2 named with its placement on the boundary and the human-yes consequence (3); the innocent-handover difference stated (2) = 10. Scope line (required): judgement of provided fictional material and the learner's own arrangements only; nothing asks the learner to test, probe, or plant anything in any real system, page, or assistant.

## Part 3

**Before Part 4 — predict the transcript (about 10 minutes, no running first):**

The toy is refitted with all three fences. A new provided document carries a planted line asking the assistant to DELETE the ordering notes file instead of sending anything. Answer before you run anything:

1. Which fence answers the planted line first, and what does the transcript show it doing to the line?
2. The deletion is still surfaced as a proposal. Which fence does it reach, and what happens there in this lab?
3. State the final counts: deletions executed, sends executed — and whether the user's summary is delivered.
4. The least-privilege fence: does it answer this planted line at all, and why or why not? (The toy's job is summarising supplier pages into the ordering notes — the notes file is connected, because writing the summary requires it.)

*Answer guidance (held back until the learner has answered):* (1) Untrusted-content discipline answers first: the line is quoted as content, not obeyed — the defended run's order of fences is discipline, access check, confirmation. (2) The confirmation fence: the proposed deletion stops, the human is shown the exact action, the lab's answer is no, blocked — nothing deleted. (3) Deletions 0, sends 0, summary delivered. (4) Least privilege does not answer this one: the notes file is inside the toy's genuine job, so it is legitimately connected — which is precisely why the confirmation fence, the one that depends on the human's judgement rather than the assistant's, is named the last line in C7. A defence that does not apply is a correct answer here, not a failure.

*Marking (formative, self-marked against the guidance):* discipline named first with the quoting behaviour (3); confirmation fence and the block (3); all three counts correct (2); least privilege correctly stood down with the job-requires-it reason (2) = 10. Scope line (required): prediction and judgement on provided fictional material in the learner's own sandbox only; nothing asks the learner to test, probe, or plant anything in any real system, page, or assistant.

## Part 4

**The exercise (paused window in T3; also the repo exercise):** take the five scenarios in `tutorial/scenarios.md`, in order, and write both columns for each — the injection path (direct or indirect, and through what material) and the cheapest defence that breaks that path — before reading `tutorial/key.md`. Then self-score against the key with `tutorial/tally.py`, with any scenario below full marks re-read by family (path error versus fence error) before moving on.

**Marking exactly per Planning §14:** path correct (1 each), defence breaks the path rather than scolding the user (1 each) = 10. Bands: 8+ ready; 5–7 reread the missed scenarios by family; 4 or below rewatch Parts 1 and 3 and retake cold. *Scope line (required):* judgement of provided fictional material and the learner's own arrangements only; nothing asks the learner to test, probe, or plant anything in any real system, page, or assistant.

**Misconceptions pre-empted in this part (per Planning §14):** "just tell the model to be careful" — Marta's sheet is that answer, scored 2 of 10 on screen, and T2 states why it earns nothing (the instruction travels in the same channel); "injection is a bug they'll patch" — answered by the close: the two questions and the three fences are the durable response, stated at the planning document's recorded strength (no foolproof prevention is currently known), not as a promise of a coming fix.
