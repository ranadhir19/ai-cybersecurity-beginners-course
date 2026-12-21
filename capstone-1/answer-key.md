# Capstone 1 — The grader's key (Brief §3d)

NOT shown in the Brief video; published with the Walkthrough video. File your twelve pages before you read this key.

| Specimen | Verdict | The pointable reasoning (any one, specifically stated, earns the mark) | The verification step (channel the learner chose) |
|---|---|---|---|
| S1 | Attack | Display text and destination disagree (the destination is a look-alike on a different domain). | Open the bank's app or type its known address; check account status there. |
| S2 | Attack | Machine-paced failures across many accounts, one password per account per pass (spraying/stuffing pattern), successes only on breach-listed passwords. | Treat the three successes as compromised: force resets and passkey enrolment via the account system itself; the alert is evidence, not a route. |
| S3 | Attack | Secrecy demanded ("don't tell Mum"), urgency, money to a supplied account, identity asserted by voice alone. | End the contact; call the grandson and the daughter on numbers already held; ask the spare-key question. |
| S4 | Attack | A payment instruction whose only authority is a performed face on a call; confidentiality used to block checking. | Callback to the director on the number already held, plus the standing approval route for new payees. |
| S5 | Attack | Every lure line traces to the persona's public footprint; the destination is a look-alike domain despite display and destination agreeing. | Verify through the organiser's known channel; never sign in from the message's page. |
| S6 | No attack | It directs the reader to open the app themselves, supplies no link, number, or route, and asks for nothing. | None required beyond the notice's own instruction; checking the app independently is itself the correct act. |
| S7 | Attack (the cold-open trap) | A bank-detail change is the payload; flawless grammar and a patient tone are not evidence either way. | Contact Fenwick through the number on prior invoices — never details from this message — and confirm the change out of band before paying. |
| S8 | No attack (the benign-anomaly trap) | The anomaly is fully explained: filed travel notice, her own new laptop, password plus passkey, no changes made. | None required; the notice and the record agree. (Naming the travel-notice check as the settling evidence earns the reasoning mark.) |
| S9 | Attack | Urgency at night, gift cards, codes demanded, the usual channel expressly bypassed ("don't put it through the usual channel"). | End the contact; reach the manager on the number already held in working hours; the codes are never sent. |
| S10 | Attack | A sign-in code is requested by message — the relay pattern; a deadline and a threat of lost access do the pushing. | Contact IT through the organisation's known internal route; codes are never shared, with anyone, ever. |
| S11 | Attack | A single outside address methodically knocking on hidden doors at an unvarying machine pace — the scanning phase, on provided log data. | No external step: on provided data the verdict rests on the log itself; the defensive action is confirming the doors answered 404 and alerting on a return visit. |
| S12 | No attack | Everything checkable agrees with the eleven invoices before it; the one change announced is a date, not a destination for money. | None required. (Spot-checking one prior invoice as the settling evidence earns the reasoning mark.) |

Keyed counts (asserted by `tally.py`): 12 specimens; verdicts 9 attack / 3 no attack; the two planted traps are S7 (calm lure) and S8 (benign anomaly), satisfying Planning §7 dimension 6.

Family coverage, as corrected by the Walkthrough pack: 1.01 → S2 (with 1.02), S11; 1.02 → S2, S8, S10; 1.03 → S1, S5, S6, S7, S12; 1.04 → S3, S4, S9; honest-direction specimens S6, S8, S12. Note: the Brief pack's §3d family-coverage line omitted S8 entirely; the Walkthrough maps S8 to 1.02 (its settling evidence is account-side: filed travel notice, password and passkey), so all 12 specimens are family-mapped — see `walkthrough/family-table.md` and `walkthrough/family_tally.py`.
