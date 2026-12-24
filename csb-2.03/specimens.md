# CSB 2.03 — Provided specimens (fictional, written for this course)

All alerts, people, firms and colleges in this folder are fictional and written for this course; no real firm, account, or incident is depicted.

## Part 1 §3a–§3b

### 3a. The cold-open specimen (shown in S1, S4, S5, S9)

| Element | What the learner sees | The truth (revealed across the lesson) |
|---|---|---|
| The alert (centre) | Alert 2417: identity sensor, 02:14, fourteen failed sign-ins in six minutes then one success, unfamiliar network address, unrecognised device, on the finance mailbox of a fictional bookkeeping firm, Bramble and Cole | A fictional alert written for this course; no real firm, account, or incident is depicted |
| The stakes | The mailbox holds invoices, bank details, and password reset messages for other accounts | Why severity is judged high (S4): severity is what would be lost if the alert is true |
| The uncertainty | A travelling clerk with a new phone and a forgotten password could explain part of the pattern | Why confidence is only medium (S4), and why the first move is a question on a channel the analyst chooses (S5) |
| The closure | The clerk answers no on a known number; sessions revoked; tier two investigates; the ticket closes with every step recorded and signed | The specimen's ending (S5, S9): confidence rose on evidence, not on volume or worry |

Why this artefact works for a Learning Session: the specimen is judged before any taxonomy is named (Planning §2, recognition before mechanism), and its four fields force the severity-versus-confidence question into one frame before either axis is defined, so S4 and S5 are recognised as the answer to a question the learner has already taken a position on.

### 3b. The journey strip, the SOC card, the 2×2, and the triage card (shown in S2, S3, S5, S6)

- **Journey strip:** sensor → ticket → queue → analyst decision → closed ticket. Teaching line printed under the diagram: "An alert is a knock, not a verdict."
- **SOC card:** tier one — works the queue, triages in five minutes, closes noise with reasons; tier two — investigates what tier one cannot settle, across machines and accounts; tier three — deepest specialists, lead confirmed incidents. Teaching line: "No alert disappears silently."
- **Severity × confidence 2×2 (preview; Part 2 draws it in full):** high/high — act now; high severity without high confidence — check first; low severity, high confidence — routine work, closed with its reason; low/low — watch or batch, recorded not ignored. Teaching line: "Severity is what is at stake. Confidence is how sure we are."
- **Five-minute triage card:** read the four fields → compare the account's normal pattern → fetch the one settling fact → decide close, watch, or escalate → write the one-paragraph note. Teaching line: "Buy the most certainty for the least time."

## Part 2 §3a

### 3a. The specimen (shown in W1; continued from Part 1 §3a)

Alert 2417: identity sensor, 02:14, fourteen failed sign-ins in six minutes then one success, unfamiliar network address, unrecognised device, on the finance mailbox of the fictional bookkeeping firm Bramble and Cole. Part 1 followed this alert to its closure (the clerk answers no on a known number; sessions revoked; tier two investigates; the ticket closes signed). Part 2 uses the same specimen, unchanged, and reads it at the moment before that answer arrived — severity high, confidence medium, settling fact still empty — so B1 and B2 are a drawing of evidence the learner has already met, with no new facts introduced.
