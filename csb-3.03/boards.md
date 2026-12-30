# CSB 3.03 Part 2 — Boards B1–B2 as provided tables

### 3a. Board B1 as a provided table (the ranked threat picture; repo-bound)

The five threats exactly as Part 1 (S4) named and ranked them, with the control Part 1 (S5) placed on each (repo: csb-3.03/threats table once Module 3 repo content lands):

| Rank | Threat (T) | One-line cost (from Part 1) | Control that answers it |
|---|---|---|---|
| 1 | T1 — leaked key | One copy ends your control of the account | Server-side key in environment variables |
| 2 | T2 — cost runaway | Helpful answers become a meter spinning in an empty room | Rate limit |
| 3 | T3 — open endpoint | Strangers use your paid service as their free one | Allowlist |
| 4 | T4 — secrets in the logs | Debugging records quietly store keys, or private material users pasted | Safe logging |
| 5 | T5 — late discovery | The first four are found by the bill | Spend alert |

### 3b. Board B2 as a provided table (the request path; repo-bound)

| Step | What happens | Boundary crossed |
|---|---|---|
| 1 | A visitor asks the app for help | — (the request is made) |
| 2 | The request arrives at your small server | The public edge |
| 3 | Inside the server the request is counted, checked against the caller's allowance, and joined with the key your server holds | Inside the server — the counting desk |
| 4 | Your server calls the model; the key crosses held by your server and never crosses back toward the visitor | The model boundary |
| 5 | The answer returns; the record is written; the answer is sent on | Where the record is written |
| 6 | Beneath the road, usage is watched against a line chosen in advance | The watch beneath the road |

### 3c. The control pins as a provided table (repo-bound)

| Pin | Control | Placed on (B2 step and boundary) | Threat it answers |
|---|---|---|---|
| 1 | Allowlist | Step 2 — the public edge | T3 — open endpoint |
| 2 | Rate limit | Step 3 — the counting desk inside the server | T2 — cost runaway |
| 3 | Server-side key in environment variables | Step 4 — the model boundary | T1 — leaked key |
| 4 | Safe logging | Step 5 — where the record is written | T4 — secrets in the logs |
| 5 | Spend alert | Step 6 — the watch beneath the road | T5 — late discovery |
