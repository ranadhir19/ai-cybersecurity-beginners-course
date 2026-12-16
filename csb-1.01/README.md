# CSB 1.01 — What AI changed: attackers and defenders

Companion material for CSB 1.01 of "AI and Cybersecurity for Beginners — The Complete Course" on The Architect's AI Workshop.

Course repository: https://github.com/ranadhir19/ai-cybersecurity-beginners-course

## Who this topic is for

A learner with general digital literacy and basic Python, and no security background at all. Every term is explained in plain language when it first appears.

## The four parts

1. **Part 1 — Learning Session.** One week seen from two desks: the attacker's and the defender's. Four costs collapsed for attackers (lure-writing, personalisation, guessing at scale, voice cloning) while careful human judgement stayed expensive. Files: `week-at-two-desks.csv` (the week's provided data) and `count_phases.py` (a short read-only listing over that table).
2. **Part 2 — Whiteboard.** The whole lesson drawn in five boards: the cost curves (illustrative shapes, never measured prices), the five-phase road with a defender at every mile, a house that explains networks, the CIA triangle, and a ten-character permission string decoded character by character. Files: `cost-accounting.md` and `five-phase-road.csv`.
3. **Part 3 — Coding Session.** A first terminal session on your own machine, in the course sandbox: where you are standing, what is there, reading a file, searching a provided log, reading permissions, who the machine thinks you are, and what is running and listening. Files: the `terminal-session/` folder.
4. **Part 4 — Tutorial (assessed exercise).** Six fictional incident cards judged by the three-question method: primary phase, the capability that became cheap, and the cheapest defence that would have stopped or exposed it. Files: the `incident-cards/` folder. Attempt the cards before opening the answer key.

## Formative checks

Parts 1 and 2 each end with a short self-marked check, collected in `exercises.md`. Do them before moving on; Part 4's assessed exercise assumes both.

## The safety rule (without exception)

You work only on provided data, or on systems you own, or on systems you hold written permission to test — inside a sandbox, never against anyone else. This course is defensive and educational throughout. No lesson teaches techniques for attacking anyone else. Every specimen in this folder is a fictional composite written for this course; no real person, company, incident, or recording is used.

## Check this folder

Run `python3 validate.py` in this folder. It confirms the required files are present, the practice files match the sizes and counts the lessons quote, and both Python listings run and produce the results the narration states.
