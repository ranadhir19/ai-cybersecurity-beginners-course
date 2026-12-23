# CSB 2.02 Part 3 — The provided table, the split, and the learned weights

Features, in the code's order: rapid_file_changes, contacts_unknown_address, watches_keystrokes, copies_itself, hides_from_process_list. The final column is the true label, supplied for this lab only so the counting can be checked. The full ten-program table is in `../programs.csv`; `classifier.py` carries it verbatim.

## §3a — The provided table and the split

**Training pile — 6 programs (3 benign, 3 malicious), labels shown (this is the learning material):**

Notes app (no flags, benign) · Backup tool (rapid file changes, benign) · Dictation tool (watches keystrokes, benign) · Invoice helper (rapid file changes + contacts an unknown address, malicious) · Folder crawler (rapid file changes + copies itself, malicious) · Cracked utility (contacts an unknown address + hides from the process list, malicious)

**Held-out pile — 4 programs (2 benign, 2 malicious), labels hidden from the judge until every verdict is in (the §3c code carries the labels only to score the run):**

T1 Mod manager (contacts an unknown address) — benign · T2 Photo editor (no flags) — benign · T3 Free game (contacts an unknown address + watches keystrokes) — malicious · T4 Trojan updater (contacts an unknown address + watches keystrokes + hides from the process list) — malicious

Teaching note printed under the corpus card: T1 and T3 are the topic's planted pair — both finish at score 2, one benign and one malicious — which is exactly what a flag-counting judge on six training rows cannot separate; §3d's citations show the shared score arriving by different flags.

## §3b — The learned weights, in one table (summary of the §3c code's counting)

| Flag | In malicious training rows (of 3) | In benign training rows (of 3) | Weight (malicious minus benign, never below zero) |
|---|---|---|---|
| contacts_unknown_address | 2 | 0 | 2 — the dearest flag in this small pile |
| rapid_file_changes | 2 | 1 | 1 — the backup tool's honest work argues it down |
| copies_itself | 1 | 0 | 1 |
| hides_from_process_list | 1 | 0 | 1 |
| watches_keystrokes | 0 | 1 | 0 — the dictation tool's honest work prices it at nothing; the pile's confessed defect |

(Full counting is the code's, not the board's: the table shows the mechanism on the five flags; the judge itself applies exactly these weights and the threshold learned in §3c — halfway between the highest benign training score, 1, and the lowest malicious training score, 2.)

## §3e — The verdict table with feature citations (the run's result, shown in C5–C6)

| Held-out program | Score | Verdict | Truth | Carried by |
|---|---|---|---|---|
| Mod manager | 2 | malicious | benign — FALSE ALARM | contacts_unknown_address (2), alone |
| Photo editor | 0 | benign | benign | no flags present |
| Free game | 2 | malicious | malicious | contacts_unknown_address (2), watches_keystrokes (0) |
| Trojan updater | 3 | malicious | malicious | contacts_unknown_address (2), watches_keystrokes (0), hides_from_process_list (1) |

Teaching line printed under the table: "A verdict without its citations is a feeling. Cite the flags, or do not file the verdict."
