# CSB 3.04 — Practice Backup and Account Review Data (Part 3)

## Provided practice backup (Part 3 §3a)

Six small fictional files Tomas cares about, with a manifest recording each file's size in bytes and SHA-256 checksum taken when the backup was made. One stored file, `recipe-card.txt`, is truncated in the backup as provided (31 of 61 bytes) — the restore test exists to catch exactly this.

| File | Manifest size (bytes) | Stored size (bytes) |
|---|---|---|
| playbook.txt | 58 | 58 |
| accounts-note.txt | 63 | 63 |
| recipe-card.txt | 61 | 31 (truncated, cut off mid-line) |
| reading-list.csv | 71 | 71 |
| household-codes-note.txt | 67 | 67 |
| travel-plan.txt | 63 | 63 |

## Provided account table (Part 3 §3a)

Ten fictional accounts, tabled with the three questions the playbook's Accounts section asks. Recovery codes kept in a `sealed envelope` or `manager vault` count as survivable; `phone photos`, `shared spreadsheet`, or `none` do not.

| Account | Password | Passkey | Recovery codes kept |
|---|---|---|---|
| email | unique | yes | sealed envelope |
| bank | unique | yes | sealed envelope |
| shopping | reused | no | phone photos |
| social | reused | no | none |
| cloud storage | unique | no | manager vault |
| forum | reused | yes | sealed envelope |
| gym | unique | yes | shared spreadsheet |
| news | unique | no | none |
| library | unique | yes | sealed envelope |
| photo service | unique | yes | manager vault |

## Expected outputs together (Part 3 §3d)

- **Restore log:** 6 files in manifest, 6 restored, 5 verified OK, 1 failed checksum (`recipe-card.txt`), 322 of 383 bytes verified OK, verdict `RESTORE INCOMPLETE - re-make the backup and test again`. Reporting this run as "verified" would be an overclaim; the log's own verdict line governs.
- **Review checklist:** 10 accounts reviewed, 6 needing action (`shopping`, `social`, `cloud storage`, `forum`, `gym`, `news`), 4 clean; reused password 3, no passkey 4, recovery not survivable 4.

## Learner's run sheet (Part 3 §3e)

1. Run `restore_test.py` on the provided practice backup; reproduce the log yourself (6 in manifest; 6 restored; 5 verified OK; 1 failed — `recipe-card.txt`; 322 of 383 bytes verified OK; verdict `RESTORE INCOMPLETE`).
2. Complete the fix the log demands: preserve the failed file and the log, re-make the practice backup from your originals, and re-run the test until the verdict reads `RESTORE VERIFIED`. Keep that final log — it is your restore evidence.
3. Run `account_review.py` and write your dated checklist from its flags: the 6 accounts needing action, each with its reasons, in the order you would fix them (accounts failing all three questions first).

Expected output: the learner's restore log (final verdict `RESTORE VERIFIED`, after the honest `RESTORE INCOMPLETE` first run and the re-make) plus the completed review checklist. A folder screenshot showing six filenames with no verification log fails the sheet: the verdict is the evidence, not the file listing.
