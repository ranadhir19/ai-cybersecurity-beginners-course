# CSB 2.01 Part 3 — The provided corpus (fictional, written for this course)

## §3a Training pile — 16 messages (8 spam, 8 wanted), labels shown (this is the learning material)

Spam: (1) "payment failed sign in now to restore your payroll account" · (2) "urgent verify your account password expires today click here" · (3) "you won a prize claim your reward now free money" · (4) "invoice payment failed update your bank details immediately" · (5) "security alert unusual sign in verify now or account locked" · (6) "free offer claim discount now limited time winner" · (7) "your parcel held pay release fee now track here" · (8) "tax refund waiting claim your refund now provide details"

Wanted: (1) "team lunch on friday please bring your own cup" · (2) "project meeting moved to tuesday agenda attached" · (3) "your library book is due back next week" · (4) "invoice for last month services payment due in thirty days" · (5) "payroll schedule for next month is now published" · (6) "please review the draft report before friday meeting" · (7) "supplier delivery arriving tuesday morning at warehouse" · (8) "family dinner on sunday bring dessert if you can"

## §3a Test pile — 10 messages (5 spam, 5 wanted), labels hidden from the judge until every verdict is in

(The §3c code in `classifier.py` carries the labels only to score the run.)

T1 "urgent payment failed verify your bank account now" (spam) · T2 "claim your free prize winner reward expires today" (spam) · T3 "parcel held pay fee now to release delivery" (spam) · T4 "account locked sign in immediately to restore access" (spam) · T5 "meeting agenda for tuesday project review attached" (wanted) · T6 "your invoice payment is due in thirty days thanks" (wanted) · T7 "payroll payment failed please check the schedule" (wanted) · T8 "library book due next week please renew or return" (wanted) · T9 "please review attached invoice and update payment schedule before friday" (spam — the calm office lure) · T10 "urgent security alert verify this sign in was you today" (wanted — the genuine alert in lure words)

Teaching note printed under the corpus card: T9 and T10 are the topic's planted pair — each borrows the other pile's vocabulary entire, which is exactly what a word-only judge cannot survive; §3d's margins (in `margins.py`) show it was not even close.

## §3b The counting idea, in one table (summary of the §3c code's learned counts)

| Word | Seen in spam (train) | Seen in wanted (train) | Argument |
|---|---|---|---|
| claim | 3 | 0 | Strongly spam — never seen in wanted mail |
| agenda | 0 | 1 | Wanted — and rare, so a modest argument |
| payment | 2 | 1 | Weak both ways — an honest word, honestly counted |

(Full counts are the code's, not the board's: the table shows the mechanism on three words; the judge itself weighs all 96 vocabulary words with one-count smoothing for words a pile never saw, exactly as the §3c code implements.)

## §3e The evidence card (shown in C7)

| Evidence row | This judge | A production gateway |
|---|---|---|
| Words in the message | Reads — its only row | Reads — one voice among several |
| Sender authorised for the claimed address | Blind | Reads (dearest row, Part 2) |
| Link's real destination | Blind | Reads (dearer row, Part 2) |
| Reply address vs sender address | Blind | Reads |
| Arrival pattern | Blind | Reads |
| Attachment behaviour | Blind | Reads |

Teaching line printed under the card: "Better evidence, priced errors, a threshold chosen on purpose — that is detection in production."
