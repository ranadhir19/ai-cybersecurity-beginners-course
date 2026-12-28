# CSB 3.04 — Exercises

## Part 1 — Formative check (judge the bad minute)

1. A friend who clicked a lure says: "First thing I did was delete the message and the downloads, then I changed my password." Name the step that was skipped, what it cost, and the correct position of the step that was done first.
2. Your playbook's backup line reads "photos copied to a portable drive, March". State why that line does not yet describe a backup, and the one test that would make it one.
3. Put these in the incident hour's order and name the missing verb: report, recover, contain.
4. Your playbook page has accounts and the incident hour, but nothing else. Name the two missing sections and the course exercise each one is copied in from.

*Guidance:* (1) Preserve was skipped — deleting first destroyed the evidence the bank or provider will ask for; contain (changing the password) is step 1, and preserve is step 2 before any cleanup. (2) A copy never restored from is a hope, not a backup; test a restore from that drive alone and watch the files open. (3) Contain, preserve, report, recover; the missing verb is preserve (second). (4) Data rules (CSB 3.01 Part 4) and Verification protocol (CSB 1.04 Part 4).

## Part 2 — Formative check (read the wall)

Answer from Boards B1, B2 and the rhythm strip:

1. A learner's playbook page has three sections: accounts, data rules and the incident hour. Name the missing section, the course exercise it is copied in from, and the two habits in the rhythm strip that keep the accounts section honest.
2. Your friend says: "I deleted the message straight away so it could not hurt anyone else, and now I am about to call the number it gave for the bank's fraud line." Name both refusals this breaks, and state the correct step order for what remains possible now.
3. Put these in the incident hour's order and name the missing verb: recover, report, contain. Then state what the missing verb hands to report, and why report cannot be written well without it.
4. A playbook's backup line reads "everything copied to a drive in March, never opened since". On the rhythm strip, which habit — stated exactly — is missing, how often should it happen, and why does the strip refuse the word "copy"?

*Guidance:* (1) Verification protocol (CSB 1.04 Part 4); the two quarterly habits are "Review accounts" and "Check recovery codes are reachable". (2) Breaks "never delete first — evidence dies" and "never take a route from the message — the liar does not direct the rescue"; run contain, preserve what remains, report via the bank card's number, then recover. (3) Contain, preserve, report, recover (missing: preserve, second); preserve hands report the message, wrong address, times and what was entered. (4) "Test a restore", monthly — a copy never restored from is only a hope.

## Part 3 — Formative check (the bad minute and the failed restore)

1. Put these in the incident hour's order and name the missing verb: report, recover, contain.
2. A learner's restore test has just failed on one file. Their plan: "Delete the faulty backup and the log at once, then delete the suspicious message from last night too, and start everything fresh." Name the step this plan skips, what deleting the log and the message each destroys, and where that step stands in the order.
3. The same learner must now report last night's wrong click. Name the routes the report goes through, and the one source of routes it must never come from.
4. The learner's playbook page holds two sections: accounts and the incident hour. Name the two missing sections, the course exercise each is copied in from, and state which of today's two outputs is filed as evidence that the monthly and quarterly habits were actually done.

*Guidance:* (1) Contain, preserve, report, recover (missing: preserve, second). (2) Skips preserve (step 2, before cleanup); deleting the log destroys the checksum-failure record, and deleting the message destroys the address, times and wording the report needs. (3) Pre-chosen routes on the playbook page (bank card number, provider's published route, workplace route where relevant); never a route supplied by the suspicious message. (4) Data rules (CSB 3.01 Part 4) and Verification protocol (CSB 1.04 Part 4); filed evidence is the restore log (monthly habit) and the dated review checklist (quarterly habit).

## Part 4 — Assessed exercise and marking (incident-hour rehearsal)

Rehearse the Friday-evening parcel scenario (`tutorial/scenario-card.md`) cold, in writing: one verb at a time in fixed order, concrete actions under each verb, pre-chosen report routes named, and the whole playbook page used. Self-score against `tutorial/model-rehearsal.md` using `tutorial/rehearsal_tally.py`.

**Marking (10 marks total):**
- **Order correct (3):** 3 = contain, preserve, report, recover in fixed order with concrete actions; 2 = one action under wrong verb or one inversion; 1 = all four verbs present but mis-sequenced; 0 = missing or unrecognisable order.
- **Preservation before cleanup (3):** 3 = message, wrong address, times and payment confirmation all saved before any cleanup; 2 = most saved, one lost to early cleanup; 1 = saved after a deletion; 0 = deletion first or nothing preserved.
- **Report routes named (2):** 1 each = bank (number on the card) and email provider (published route on the playbook page); a route from the suspicious message scores 0 and voids the route it replaces.
- **Playbook complete (2):** 2 = all four sections used and named with source exercises, exposed-data record written, missed verification check written back, and Part 3's restore log and review checklist filed; 1 = partly complete; 0 = no page or incident steps alone.

**Bands:** 8 or better = `ready`; 5 to 7 = `fix-the-gaps`; 4 or below = `rewatch`.

**Scope line:** Every check and rehearsal runs on provided fictional material and the learner's own accounts, devices and data only; nothing asks you to contact, test or investigate any real message, account, system or person other than your own providers through their own published routes.
