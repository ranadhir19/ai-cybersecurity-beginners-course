# CSB 3.03 — Exercises

## Part 1 — Formative check (judge the launch)

1. A friend says: "My key is safe in my app — it is buried in the code, nobody reads code that closely." Name the two facts that answer this, in two sentences at most.
2. Your app has a strong, secret key and an allowlist, but no rate limit and no spend alert. A faulty loop in your own code starts calling it all night. Which threat arrives anyway, and which of the two missing controls would have slowed it, and which would have told you?
3. Of these three, which finding is critical: (a) full user prompts stored in logs by default; (b) the key committed to a public repository; (c) no plan to rotate the key after a leak.
4. Your startup log prints the first characters of the key "just to prove it loaded". State the safe-logging rule this breaks and what the log should record instead.

*Guidance:* (1) Client code can always be read by whoever holds the device or downloads the page — obscurity protects nothing; and a public repository remembers earlier versions, so deleting the line later does not uncopy a copied key. (2) Cost runaway arrives anyway; the rate limit would have slowed it, and the spend alert would have told a human it had begun. (3) (b) — a published key ends control of the account; (a) is medium and (c) is low. (4) Never log a key, not even part of one, and redact before writing; log metadata only (that a key was loaded, time, outcome, error name if it failed).

## Part 2 — Formative check (pin the road)

Answer from Boards B1 and B2:

1. A builder puts the key in visitor (client) code because it is buried in small print. Which B2 step does this break, why is small print not protection, and where does the key live instead?
2. Why does T1 (leaked key) sit at rank 1 on B1 while T5 (late discovery) sits at rank 5?
3. Place both the rate limit and the spend alert on B2's numbered steps, name the threat they partner against, and state why the rate limit is a security control rather than merely a billing feature.
4. At which B2 step does safe logging stand, which threat does it answer, and what should a log line record instead of a full prompt?

*Guidance:* (1) Step 4 (the model boundary); client code is always readable; the key belongs server-side in an environment variable. (2) A leak ends control of the account; an alert lends time to discover it. (3) Rate limit at step 3 (counting desk), spend alert at step 6 (watch beneath the road), answering T2 (cost runaway); the rate limit stands on the request road itself and refuses excess callers on security grounds. (4) Step 5 (where the record is written), answering T4 (secrets in the logs); log caller, outcome and prompt size in characters — metadata, never the secret or full prompt.

## Part 3 — Formative check (predict the probes)

A small lab app uses `ALLOWLIST = {"sam", "priya"}` and `RATE_LIMIT = 3`. Seven probes arrive: a stranger ×1, Sam ×4, Priya ×2.

1. How many probes are there, how many are answered, and how many refused?
2. Which fence refuses the stranger, and at what point — before or after any model call?
3. Sam's fourth call: answered or refused, by which fence, and why is that fence the one that answers a welcomed caller?
4. The log afterwards: how many lines, how many contain the key, how many store a full prompt?

*Guidance:* (1) 7 probes, 5 answered, 2 refused (stranger refused once by allowlist; Sam 3 answered and 4th refused by rate limit; Priya 2 answered). (2) The allowlist, at the door, before any model call. (3) Refused by the rate limit: Sam is welcomed, so the allowlist passes him, and the ceiling answers excess by a welcomed caller. (4) 7 log lines, 0 containing the key, 0 storing a full prompt.

## Part 4 — Assessed exercise and marking (pre-launch checklist)

Run the eight-item checklist (`tutorial/checklist.md`) cold against the provided demo app as found (or your own personal project), filing one issue per failed check in severity order, each located and carrying a concrete proposed fix. Self-score against `tutorial/model-filing.md` using `tutorial/prelaunch_checklist.py`.

**Marking (10 marks total):**
- **Findings real and located (4):** 4 = every failed check filed and located to its file, line or setting; 3 = most filed and located, one vague or missing; 2 = about half; 1 = one or two real and located; 0 = none.
- **Severity ordered (3):** 3 = checklist severity order with Part 1's labels (critical, high, medium, low); 2 = mostly right, one inversion; 1 = some labels, order scrambled; 0 = no labels, or inverted.
- **Fixes proposed (3):** 3 = every filed finding carries the concrete fix its check names; 2 = most do; 1 = one concrete fix among vague intentions; 0 = problems only.

**Bands:** 8 or better = `ready`; 5 to 7 = `fix-the-gaps`; 4 or below = `rewatch`.

**Scope line:** Every check and exercise runs on provided fictional material or the learner's own project and accounts only, in a sandbox; nothing asks you to look for, test or use any real key, repository, app or system belonging to anyone else.
