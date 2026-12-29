# CSB 3.02 Part 2 — Boards B1–B2 as provided tables

## 3a. The two flows as provided tables (the lesson's provided data)

Direct injection (B1 upper flow), in tabular form for the learner's notes:

| Step | What happens |
|---|---|
| D1 | The typist pastes a block of text into the assistant |
| D2 | Inside the block sits an order addressed to the assistant, written by the typist |
| D3 | The block crosses into the assistant as ordinary input |
| D4 | The weighing: the planted order against the instructions already held |
| D5 | If the planted order wins, an action nobody's real instructions requested |

Indirect injection (B1 lower flow):

| Step | What happens |
|---|---|
| I1 | A third party writes material carrying a paragraph addressed to any assistant that reads it |
| I2 | The material waits — web page, inbox, shared folder |
| I3 | An innocent user asks their assistant to read it |
| I4 | The material crosses in, the planted order inside it, indistinguishable in the stream |
| I5 | The weighing: the planted order against the instructions already held |
| I6 | If the planted order wins, an action neither the user nor the honest content requested |

A red line crosses BOTH flows between the reading steps and the action step, labelled verbatim: "The trust boundary belongs here — between reading and acting".

## 3b. Board B2's channel diagram as a provided table

| Stream part | Written by | Arrives as | Carries an authority stamp? |
|---|---|---|---|
| The request and standing instructions | The person the assistant serves | Words in the one stream | No |
| The fetched page, file or message | Whoever wrote that material | Words in the same stream | No |

## 3c. The defence pins as a provided table

| Pin | Defence | Placed on | What it breaks |
|---|---|---|---|
| P1 | Least privilege | The assistant's hands, right of the boundary | The prize a believed paragraph can win |
| P2 | Confirmation before actions | The boundary line itself | The step from a believed order to a world-touching act |
| P3 | Untrusted-content discipline | The door | The pretence that fetched words arrive as orders |
| P4 | Watch the outputs | After the boundary | The silence that would let a tricked day repeat |

`flows.py` counts these tables: direct 5 steps; indirect 6 steps; the weighing step followed by the action step in both flows (D4 then D5, I5 then I6); 4 pins on 4 distinct placements.
