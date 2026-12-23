# CSB 2.02 Part 4 — The six-month results table and the operations note

## §3b — The six-month results table (fictional provided data)

One fictional behaviour detector — the coding session's flag-counting judge, grown up and left on duty — audited monthly on 200 hand-labelled programs (100 malicious, 100 benign), plus a fixed golden set of 40 known programs (old familiar cases, benign and malicious) rescored every month as a control. The five behaviour flags are Part 1's: rapid_file_changes, contacts_unknown_address, watches_keystrokes, copies_itself, hides_from_process_list. The same table is provided as data in `../six-month-results.csv`.

| Month | Caught (of 100 malicious) | Missed | Blocked benign (of 100) | Accuracy | Golden set (of 40) | Rows with any flag recorded | Misses using the slow-start pattern |
|---|---|---|---|---|---|---|---|
| Jan | 92 | 8 | 6 | 93.0% | 38 (95.0%) | 156 (78.0%) | 1 of 8 |
| Feb | 90 | 10 | 6 | 92.0% | 38 (95.0%) | 155 (77.5%) | 3 of 10 |
| Mar | 86 | 14 | 7 | 89.5% | 38 (95.0%) | 157 (78.5%) | 8 of 14 |
| Apr | 81 | 19 | 7 | 87.0% | 38 (95.0%) | 154 (77.0%) | 15 of 19 |
| May | 44 | 56 | 7 | 68.5% | 28 (70.0%) | 82 (41.0%) | 12 of 56 |
| Jun | 45 | 55 | 8 | 68.5% | 28 (70.0%) | 84 (42.0%) | 13 of 55 |

Teaching note printed under the table: the series is built with both failure shapes in it, in sequence — a four-month slope (January–April) and a one-month step (May) that then holds flat. A learner who reports only one shape has read only half the table; the diagnostic columns (golden set, flag presence, the misses' pattern) exist precisely so the two shapes can be told apart from evidence, not from the headline line.

## §3c — The provided operations note (fictional; part of the exercise evidence)

> **Ops note, 1 May:** "The sandbox image was updated overnight. Its log format changed: two fields were renamed, and until the parser is updated the behaviour feed will carry no value for them." — The two renamed fields are the ones that feed the contacts_unknown_address and hides_from_process_list flags. The note was filed with the May results and is part of the provided evidence; no repair had been made by the end of June.
