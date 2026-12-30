# CSB 3.03 — Exercises

## Part 1


**Before Part 2 — judge the launch (about 10 minutes, provided material and the learner's own project only):**

1. A friend says: "My key is safe in my app — it is buried in the code, nobody reads code that closely." Name the two facts that answer this, in two sentences at most.
2. Your app has a strong, secret key and an allowlist, but no rate limit and no spend alert. A faulty loop in your own code starts calling it all night. Which threat arrives anyway, and which of the two missing controls would have slowed it, and which would have told you?
3. Of these three, which finding is critical: (a) full user prompts stored in logs by default; (b) the key committed to a public repository; (c) no plan to rotate the key after a leak.
4. Your startup log prints the first characters of the key "just to prove it loaded". State the safe-logging rule this breaks and what the log should record instead.

*Answer guidance (held back until the learner has answered):* (1) Client code can always be read by whoever holds the device or downloads the page, however small or scrambled the key looks — obscurity protects nothing; and a public repository remembers earlier versions, so deleting the line later does not uncopy a copied key. (2) Cost runaway arrives anyway; the rate limit would have slowed it (a ceiling per caller, and your own loop is a caller), and the spend alert would have told a human it had begun — the limit and the alert are partners, not duplicates. (3) (b): a published key ends control of the account, which is what critical means here; (a) is medium and (c) is low on this lesson's table (§3c). (4) Never log a key, not even part of one, and redact before writing, not before sharing; the log should record that a key was loaded, with time, outcome and an error name if it failed — metadata, never the secret.

*Marking (formative, self-marked):* client code always readable and repository history both stated (3); cost runaway named with the limit slowing and the alert telling, correctly assigned (3); (b) chosen with the critical standard stated (2); the never-log-a-key rule named with a metadata alternative stated (2) = 10. This mirrors Part 4's assessed marking (findings real and located 4, severity ordered 3, fixes proposed not just problems listed 3 = 10): items 1–4 practise locating a real finding, ordering it by this lesson's severity standard, and naming the fixing control, which is exactly the shape Part 4 marks. Scope line (required): judgement of provided fictional material and the learner's own project and accounts only; nothing asks the learner to look for, test, or use any real key, repository, or system belonging to anyone else.

**Misconceptions pre-empted in this part (per Planning §14):** "obscurity protects a key" — answered in S1/S3 (small print is still print; client code is always readable) and re-tested in formative item 1; "rate limits are a billing feature" — answered in S6 (they are a security control, Planning §14, OWASP LLM10 in embryo) and re-tested in formative item 2. Both are re-tested hands-on in Part 3's hardening lab and priced into Part 4's marking.

---

## Part 2


**Before Part 3 — read the wall (about 10 minutes, judgement only, provided material and the learner's own project only):**

Answer from the two drawings, in your own words:

1. A builder says: "My key is safe in my app — it is scrambled and buried deep in the code the browser downloads, nobody reads code that closely." On B2, at which step does this comfort fail, and what does the board say instead about where the key should live?
2. On B1, a friend wants to fix late discovery first because it is "the one that costs the money", and leave the leaked key for later. State, in two sentences at most, why the board's order answers this the other way round.
3. Your app has a strong key held server-side and an allowlist, but no rate limit and no spend alert. A faulty loop in your own code starts calling all night. Which pin is missing at which step, which other pin is missing beneath the road, and which B1 threat arrives anyway — and is the rate limit you are missing a billing feature or a security control?
4. A log written at step 5 records the full prompt and the first characters of the key "just to prove it loaded". Name the pin that belongs at step 5, what it should record instead, and which B1 row (by number and name) this log is feeding.

*Answer guidance (held back until the learner has answered, in the Part 1 pattern):* (1) It fails at step 4, the model boundary: client code can always be read by whoever holds the device, however small or scrambled the key looks — obscurity protects nothing, small print is still print. The key should live outside the code, in an environment variable, read by your server alone, so nothing in visitor code carries it. (2) Late discovery (row 5) only lends the other threats their time; the leaked key (row 1) is the threat that ends control of the account, and a ranking is a spending plan for attention — care taken on row 5 does not survive a password already published at row 1. The alert finds a leak early; it does not unpublish it. (3) The rate limit is missing at step 3, the counting desk inside the server — your own loop is a caller, and a ceiling per caller would have slowed it; the spend alert is missing at step 6, the watch beneath the road, which would have told a human it had begun; the threat that arrives anyway is T2, cost runaway (B1 row 2). The rate limit is a security control, not a billing feature: it stands on the request road itself and decides in advance how fast any one caller may spend (Planning §14, OWASP LLM10 in embryo). (4) Safe logging belongs at step 5. It should record time, caller, size, outcome and an error name — that a key was loaded, never any part of the key, and never the full prompt by default — redacted before writing, not before sharing. The log as written feeds row 4, T4 secrets in the logs.

*Marking (formative, self-marked against the guidance):* step 4 named with client code always readable and the environment-variable home stated (3); the row 1 before row 5 reasoning stated (the alert lends time, the leak ends control) (2); rate limit at step 3 and spend alert at step 6 both placed, T2 named, and the rate limit correctly called a security control (3); safe logging named at step 5 with a metadata alternative stated and row 4 / T4 identified (2) = 10. This mirrors Part 4's assessed marking (findings real and located 4, severity ordered 3, fixes proposed not just problems listed 3 = 10): items 1–4 practise locating a real finding on the path, ordering it by B1's ranking, and naming the fixing pin, which is exactly the shape Part 4 marks. Scope line (required): judgement of provided fictional material and the learner's own project and accounts only; nothing asks the learner to look for, test, or use any real key, repository, or system belonging to anyone else.

**Misconceptions pre-empted in this part (per Planning §14):** "obscurity protects a key" — answered in W7 against B2 step 4 (client code is always readable; small print is still print) and re-tested in formative item 1; "rate limits are a billing feature" — answered in W6/W7 (the limit stands on the request road itself, a security control, Planning §14, OWASP LLM10 in embryo) and re-tested in formative item 3. Both are re-tested hands-on in Part 3's hardening lab and priced into Part 4's marking.

---

## Part 3


**Before Part 4 — predict the probe results (about 10 minutes, no running first):**

The hardened demo is refitted with the same four repairs, but the class has grown: the allowlist now names five classmates, and the rate limit is 3 calls per caller per hour. A new probe set arrives: the stranger calls once; Sam calls four times in a row; Priya calls twice. Answer before you run anything:

1. How many probes are there, how many are answered, and how many refused?
2. Which fence refuses the stranger, and at what point — before or after any model call?
3. Sam's fourth call: answered or refused, by which fence, and why is that fence the one that answers a welcomed caller?
4. The log afterwards: how many lines, how many contain the key, how many store a full prompt?

*Answer guidance (held back until the learner has answered):* (1) 7 probes, 5 answered, 2 refused: the stranger refused once (allowlist), Sam 3 answered and his fourth refused (rate limit), Priya 2 answered. (2) The allowlist, at the door, before any model call — no key used, no quota spent. (3) Refused, by the rate limit: Sam is welcomed, so the door list passes him; the ceiling is the fence that answers excess by a welcomed caller. (4) 7 log lines (every probe is logged, answered or refused), 0 containing the key, 0 storing a full prompt.

*Marking (formative, self-marked against the guidance):* totals exactly right (3); allowlist refusal placed before any model call (3); Sam's fourth call refused by the rate limit with the welcomed-caller reason (2); log counts 7 / 0 / 0 (2) = 10. Scope line (required): prediction and judgement on provided fictional material in the learner's own sandbox only; nothing asks the learner to test or probe any real system, app, endpoint or key.

**Misconceptions pre-empted in this part (per Planning §14):** "obscurity protects a key" — the as-found key was small print in downloaded code and the before run shows what that print is worth (C2, C7); "rate limits are a billing feature" — the limit refuses a welcomed classmate on security grounds in the learner's own run (C6, C7). Both are answered from the lab's measured outputs, not from assertion.

---

## Part 4


The exercise is §3b's checklist run cold in the T3 window (against the provided demo as found, or the learner's own project) and keyed in T4–T6. **Marking exactly per Planning §14:** findings real and located (4), severity ordered (3), fixes proposed not just problems listed (3) = 10.

- **Findings real and located (4):** 4 = every failed check filed as a finding, each located to its file, line or setting; 3 = most filed and located, one vague or missing; 2 = about half; 1 = one or two fully real and located, the rest vague, invented or inverted; 0 = none.
- **Severity ordered (3):** 3 = filed in the checklist's severity order with Part 1's labels (critical, high, medium, low); 2 = labels mostly right, one inversion; 1 = some labels, order scrambled; 0 = no labels, or the one label given inverted (a high finding called low).
- **Fixes proposed (3):** 3 = every filed finding carries the concrete fix its check names; 2 = most do; 1 = one concrete fix among vague intentions ("clean it up" earns nothing); 0 = problems only.

Bands: 8 or better ready; 5 to 7 fix the gaps, by column; 4 or below rewatch Parts 1–3 and file again, cold. Scope line (required): the checklist runs on provided material or the learner's own project and accounts only, in a sandbox; nothing asks the learner to look for, test or use any real key, repository, app or system belonging to anyone else.

**Misconceptions pre-empted (per Planning §14):** "obscurity protects a key" — Jonas's J4 is that comfort, filed as a non-issue over the two critical findings, and T4 answers it head-on (small print is still print; a repository remembers its earlier versions); "rate limits are a billing feature" — Jonas's J2 is that filing (high called low, a billing tidy-up, after launch), and T5 answers it from Part 2's board (the limit stands on the request road and refuses callers on security grounds — a security control, Planning §14, OWASP LLM10 in embryo). Both misconceptions cost Jonas marks in two columns each, which is how the marking prices them.

---
