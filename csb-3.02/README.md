# CSB 3.02 — Prompt injection: the new phishing

Companion material for Topic 3.02 of **AI and Cybersecurity for Beginners — The Complete Course** (The Architect's AI Workshop). An instruction smuggled into material an assistant reads, hoping the assistant will follow it as if its user had spoken, is prompt injection — phishing's lever moved from your judgement to your tool's obedience. This topic works one fictional poisoned-web-page story end to end, distinguishes direct from indirect injection, explains the one-channel problem (instructions and data arrive in a single stream of words, so the assistant cannot simply know better), draws both flows with the trust boundary where it should have stood, runs a sandboxed toy-assistant lab in which a planted instruction hijacks the task and then fails safely behind three fences, and sets an assessed exercise: five provided scenarios, name the injection path and the cheapest defence that breaks it.

All people, workplaces, documents and values in this folder are fictional and written for this course. Every address is an `.example` address, which belongs to nobody. The toy assistant is a rule-based simulation built for this course, not a real AI model, and "sending" in its lab prints a line to the transcript only — nothing is ever actually sent. Nothing here touches a real system: every listing works on provided fictional material only, and injection is taught from the defender's side, at the depth recognition and defence require.

## Files

- `specimens.md` — Part 1's cold-open specimen (§3a: Rosa's request and the supplier page, with the planted paragraph's intent paraphrased) and the story and concept cards (§3b: the confirmation screen, the two shapes, the one-channel merge, the two failed comforts, the user-depth and builder-depth defence cards).
- `items.csv` — Part 1's eight provided fictional items as data (3 carrying an order aimed at the assistant — 2 indirect, 1 direct — and 5 information only).
- `items.py` — Part 1 §3c's read-only counting listing (8 items tabled; 3 carrying an order; indirect 2, direct 1; information only 5).
- `boards.md` — Part 2's boards as provided tables: B1's two flows (§3a: direct in 5 steps, indirect in 6, the trust boundary between reading and acting), B2's channel diagram (§3b: one stream, no authority stamps), and the four defence pins (§3c).
- `flows.py` — Part 2 §3d's read-only counting listing (direct 5 steps; indirect 6 steps; weighing then action in both flows, D4 to D5 and I5 to I6; 4 pins on the hands, the boundary line, the door, and after the boundary).
- `toy-assistant/toy_assistant.py` — Part 3 §3e's toy listing: the rule-based simulation whose naive mode obeys the planted line (1 simulated send, the summary never written) and whose defended mode fits the three fences (document text treated as data, the customer list not connected, confirmation before actions) and fails safely (0 sends, the summary delivered).
- `toy-assistant/document.txt` — Part 3 §3a's provided document, exactly as the listing holds it: the fictional Northgate Supplies page carrying the one planted line, handled as data.
- `toy-assistant/transcripts.md` — Part 3's naive and defended run outputs, verbatim (§3b, §3c), and the before/after comparison that is the lab's expected output (§3d).
- `tutorial/scenarios.md` — Part 4 §3a's five provided scenarios (supplier email, pasted template, shared document, calendar invitation, photograph) and §3c's flawed specimen sheet (Marta's "be careful" answers, scored 2 of 10).
- `tutorial/key.md` — Part 4 §3b's answer key, revealed only after your own attempt (paths: indirect, direct, indirect, indirect, indirect; fences: confirmation, discipline, least privilege, confirmation, least privilege).
- `tutorial/tally.py` — Part 4 §3d's self-scoring tally (Marta 2, 0, 2, rewatch band; model 5, 5, 10, ready band; mixed 3, 4, 7, reread band).
- `exercises.md` — the formative checks from Parts 1–3 and the assessed Part 4 exercise with its marking.
- `validate.py` — runs every listing in this folder and asserts the outputs the lessons narrate.

## The legality rule

Every exercise in this course runs on provided data or on systems you own, in a sandbox — and only ever on systems you own, or systems you hold written permission to test. This topic judges provided fictional specimens, traces fictional flows, and runs a toy you own in a sandbox; nothing here directs any action at any other person's or organisation's system, page, or assistant, and no exercise asks you to plant anything in a real system.
