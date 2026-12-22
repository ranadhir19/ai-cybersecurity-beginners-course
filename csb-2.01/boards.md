# CSB 2.01 Part 2 — Boards B1–B3 (repo-bound)

## Board B1 — The feature table

The specimen is the payroll warning in `specimens.md` (Part 2 §3a). The same table is provided as data in `feature-table.csv`.

| # | Feature | Value for the specimen | Cost to make innocent (W3) |
|---|---|---|---|
| 1 | Link destination differs from displayed text | Yes | Dearer — the destination must be a place the sender controls |
| 2 | Sender authorised for the claimed address | No | Dearest — entitlement is granted by the address's owner |
| 3 | Reply address differs from sender address | Yes | Cheap-to-dearer — hiding it breaks the sender's own reply path |
| 4 | Urgency words (count) | 3 | Free — polish costs nothing |
| 5 | Attachment present | No | (Neutral row — accuses nothing either way) |
| 6 | Arrival hour matches sender's office hours | No (03:12) | Cheap — a sender can schedule |

Teaching line printed under the table: "No row says spam. No row says wanted. The verdict weighs the rows together."

## Board B2 — The confusion matrix, priced

Worked river: 200 provided messages (100 spam, 100 wanted), judged at the balanced threshold.

| Verdict ↓ / Truth → | Spam (100) | Wanted (100) |
|---|---|---|
| **Blocked** | 92 — lure blocked (correct) | 3 — wanted blocked: FALSE POSITIVE, 20 units each |
| **Delivered** | 8 — lure delivered: FALSE NEGATIVE, 50 units each | 97 — wanted delivered (correct) |

Derived figures stated on the board: correct 189 of 200 = 94.5%; error bill 8 × 50 + 3 × 20 = 400 + 60 = 460 units. Unit costs are declared teaching figures, printed on the board as such.

## Board B3 — The threshold slider at three fixed positions

Same 200-message river, same unit costs (delivered lure 50, eaten wanted 20); only the threshold moves.

| Position | Lures blocked | Lures delivered (FN) | Wanted blocked (FP) | Wanted delivered | Error bill |
|---|---|---|---|---|---|
| Cautious | 98 | 2 | 15 | 85 | 2 × 50 + 15 × 20 = 400 |
| Balanced | 92 | 8 | 3 | 97 | 8 × 50 + 3 × 20 = 460 |
| Permissive | 70 | 30 | 1 | 99 | 30 × 50 + 1 × 20 = 1,520 |

Teaching line printed under the board: "Moving the line never reduces both errors. It trades one for the other — and the prices decide which trade is wise."

`matrix_and_threshold.py` (Part 2 §3e) reproduces all three settings, the balanced accuracy (0.945), and the base-rate warning (10,000 messages, 10 of them spam: blocked pile 109, of which 100 wanted).
