# CSB 2.03 Part 3 — The provided queue, sorting rule, triage notes and expected output

### 3a. The provided queue (repo-bound; fictional, written for this course)

Harbourline Foods is a fictional food distributor invented for this lesson. Severity is a score from 1 to 5; confidence is low, medium, or high; the evidence line is the checkable facts the raising sensor recorded.

| ID | Source | Severity | Confidence | Evidence (one line, as the sensor recorded it) |
|---|---|---|---|---|
| Q01 | identity sensor | 5 | high | Payroll account: password changed, then a new sign-in device enrolled four minutes later; the account's owner, reached on a held number, says neither was them |
| Q02 | server sensor | 5 | medium | Database server began sending data to an unfamiliar outside address at 02:40; no change record on file for tonight |
| Q03 | email gateway | 4 | high | One lure message delivered to 30 staff inboxes; its link's destination does not match its displayed text, in the pattern of three earlier blocked lures |
| Q04 | endpoint sensor | 4 | low | One program on one laptop raised a single behaviour flag (contacts an unknown address); no second flag, no second witness |
| Q05 | network sensor | 3 | high | Door-knocking pattern across the firm's own addresses, matching the scheduled, written-permission security scan confirmed for tonight |
| Q06 | identity sensor | 4 | medium | Executive sign-in from a new country on a recognised device; a travel notice exists on file but has not been confirmed with the executive's office |
| Q07 | email gateway | 2 | low | One marketing message flagged for urgency words; sender checks pass; no link mismatch found |
| Q08 | endpoint sensor | 3 | medium | Laptop disk process running far longer than its normal pattern; the laptop's owner reports a large photo archive being copied, unverified |
| Q09 | server sensor | 5 | high | Shared payments file's permission changed to everyone-may-change; the access log shows reads by two accounts since the change |
| Q10 | network sensor | 2 | medium | Office printer contacting an outside address at irregular hours; the address resembles, but does not exactly match, its maker's update service |
| Q11 | identity sensor | 3 | low | Three failed sign-ins on a clerk's account at midday; the clerk is on leave and has not been reached |
| Q12 | email gateway | 1 | low | A second flag on the same marketing message as Q07, raised by a different rule on the same gateway |

### 3b. The sorting rule, in one table (summary of the §3c code's ordering)

| Order | Quadrant | Entry condition | The job |
|---|---|---|---|
| 1st | Act now | severity 4–5 and confidence high | Contain first; investigate while containing |
| 2nd | Check first | severity 4–5 and confidence below high | Fetch the one settling fact, urgently |
| 3rd | Routine work | severity 1–3 and confidence high | Do it properly; close with its reason |
| 4th | Watch or batch | severity 1–3 and confidence below high | Record it, name its promotion condition, batch duplicates |

Tie-breaks inside a quadrant: higher severity first, then higher confidence (high above medium above low), then the lower alert number. The rule is Part 2's 2×2 with its action order made mechanical — nothing in it is new doctrine; it is the whiteboard, coded.
### 3e. The three triage notes (the lab's written output; shown in C7)

> **Note 1 — Q01 (act now).** Identity sensor, severity five, confidence high: a payroll account's password was changed and a new sign-in device enrolled four minutes later, and the owner, reached on the number already held, denies both. Decision: act now. Sessions frozen and the payroll run held while tier two investigates; the enrolment record is preserved untouched. Outstanding: how the change was authorised, which tier two now owns. This decision changes only if the enrolment is shown to be the owner's own, evidenced, not asserted. Signed: the analyst on duty.

> **Note 2 — Q02 (check first).** Server sensor, severity five, confidence medium: the database server began sending data to an unfamiliar outside address at 02:40, with no change record on file for tonight. Decision: check first, urgently — the traffic is watched, not yet blocked, so the evidence survives the checking. First action taken: the records check for the backup provider signed last month is with the firm's administrator, answer owed within the hour. If the address is not that provider, this alert is promoted to act now and tier two is called in the same minute. Signed: the analyst on duty.

> **Note 3 — Q07 and Q12 (watch or batch).** Email gateway, severity two and one, confidence low: two rules on one gateway flagged the same marketing message; sender checks pass and no link mismatch was found. Decision: batch as one ticket — Q12 is merged into Q07, in writing, not deleted. No analyst time is spent beyond this note unless a link mismatch or a second recipient report appears, either of which promotes the ticket to routine work. The merge, not the message, is what this note exists to record. Signed: the analyst on duty.

### 3f. Expected output (Planning §14: an ordered queue with per-alert first actions)

The learner's submission, in this form:

> **The ordered queue:** all twelve alert numbers in the order the rule produces, each with its quadrant named.
> **Per alert:** its first action (act now), its settling fact (check first), its closing reason (routine work), or its promotion condition (watch or batch); a merged duplicate names the ticket it merged into.
> **Three triage notes:** for the alerts the exercise sheet names, one paragraph each in the §3e shape — fields restated, decision, first action, outstanding fact, the condition that would change the decision, signed.

---
