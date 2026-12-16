# CSB 1.01 Part 4 — the assessed exercise: six incident cards

**About 40 minutes, paper and your own notes only.**

All six cards are fictional composites written for this course; no real person, company, incident, or recording is used.

For each card, write three answers: (a) the primary phase — recon, scanning, exploitation, access, report and fix — or the verdict that there is no attack; (b) the AI capability that became cheap and made the card possible, or, on a defender's card, the defensive cost that fell; (c) the cheapest defence that would have stopped or exposed the incident.

Then record your self-marks in `verdict-sheet.csv`, run `tally.py` in this folder, and write the one line naming the question you found hardest (phase / capability / cheapest defence) at the foot of your own notes. Mark yourself against `answer-key.md` only after you have answered all six cards.

Marking: phase correct (1 each), capability plausible (1 each), defence actually cheapest-effective rather than most technical (2 each) — 24 marks in total.

Scope line (required): this exercise is judgement of provided fictional cards and reflection on your own arrangements only; nothing in it asks you to test, scan, probe, or contact any real system, account, or person, and no card is to be re-enacted.

---

> **Card 1 — The Helpful Invoice.** A small training company receives an email that looks exactly like its regular supplier's invoice. The wording is flawless, the project named in it is real — the company mentioned the project in a public post last month — and the amount is the amount expected. At the foot of the invoice the bank details are new, and a polite note asks for payment today so the project is not delayed.

> **Card 2 — The Night of a Thousand Knocks.** The log of a small shop's website records thousands of requests in a single hour, each asking for a slightly different hidden page — old admin pages, backup pages, pages the shop never linked anywhere. No page of value answers, nothing is bought, and no human visitor was awake to make the requests.

> **Card 3 — The Borrowed Voice at the Bookkeeper's Desk.** A bookkeeper at a small firm receives a voice note that sounds exactly like the firm's owner: warm, hurried, plausible. It asks her to buy gift cards today as a surprise for a client, and to send the card numbers to the owner when she has them, keeping it quiet so the surprise is not spoiled.

> **Card 4 — The Password That Worked Everywhere.** A games forum is breached and its members' passwords are taken. Weeks later, at three in the morning, someone signs in to a staff mailbox at a small company with the correct password — the same password its owner used at that forum — and sets the mailbox to forward every invoice it receives to an outside address.

> **Card 5 — The Polished Applicant.** A hiring manager receives a covering letter for an advertised job. The letter is beautifully polished, well structured, and mentions three details from talks the manager gave in public and posted online. It asks for one thing only: to be considered for the job, through the normal application route.

> **Card 6 — The File Everyone Could Change.** Overnight, software at a small company groups the day's alerts and flags one shared file whose permission line lets everyone who can reach the machine read and change it. In the morning a staff member checks the file, corrects its permission so only its owner may change it, checks the neighbouring files, and writes what happened into the team's notes.
