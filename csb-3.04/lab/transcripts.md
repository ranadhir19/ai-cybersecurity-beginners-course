# CSB 3.04 Part 3 — The restore-and-review lab: provided data, listings, verified outputs and run sheet

The lab listing itself is `restore_and_review.py` in this folder, copied verbatim from the verified lab record. The sections below are the pack's own provided data, listings, verified outputs, expected-output note and learner run sheet, reproduced exactly as authored.

### 3a. The provided practice data (the lab specimens; repo-bound)

The practice backup: six small fictional files Tomas cares about, with a manifest recording each file's size in bytes and SHA-256 checksum taken when the backup was made. One stored file, recipe-card.txt, is truncated in the backup as provided — that is the lab's honest wrinkle, and the restore test exists to catch exactly it.

| File | Manifest size (bytes) | Stored size (bytes) |
|---|---|---|
| playbook.txt | 58 | 58 |
| accounts-note.txt | 63 | 63 |
| recipe-card.txt | 61 | 31 (truncated, cut off mid-line) |
| reading-list.csv | 71 | 71 |
| household-codes-note.txt | 67 | 67 |
| travel-plan.txt | 63 | 63 |

The account table: ten fictional accounts, each tabled with the three facts the playbook's accounts section asks about — password unique or reused, passkey enrolled yes or no, and where recovery codes are kept. Recovery kept in a sealed envelope or the manager vault counts as survivable; phone photos, a shared spreadsheet, or nowhere at all does not.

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

The lab listing is staged at `hidden_files/csb304p3_lab/restore_and_review.py` for the csb-3.04 repo landing when Module 3 repo content lands.

### 3b. Listing 1 — the restore test (run exactly as written; output verified)

```python
import hashlib

MANIFEST = {
    "playbook.txt": (58, "9174f3630ffa73cf4b6df5bc67baa6d90cb14b75315196a108d3874d4015bcc3"),
    "accounts-note.txt": (63, "53ea0bda60ee3aa3f9b3b1be4e544ed797f8074646a4e16f3742cfd1d0365f46"),
    "recipe-card.txt": (61, "01a38da6a7232f9ddebebc321b2a0733394b93cb08aaefef5ca3b44b4bf585d2"),
    "reading-list.csv": (71, "608d76f8a5aa17a4994eff71d2373f79aa6627584fa8b39f5ab870d03d4de70d"),
    "household-codes-note.txt": (67, "50f99982d84617452844f517532a64446dbebb75aacb97316e673b6b6e016682"),
    "travel-plan.txt": (63, "523a9d3624a51d40212a038e68f7e70b90b8464c35307307d451fb8a6d0ea463"),
}
BACKUP = {
    "playbook.txt": "My one-page playbook: contain, preserve, report, recover.\n",
    "accounts-note.txt": "Accounts section: manager holds unique passwords; passkeys on.\n",
    "recipe-card.txt": "Grandmother's soup: onions, len",
    "reading-list.csv": "title,finished\nThe Left Hand of Darkness,yes\nA Field Guide to Birds,no\n",
    "household-codes-note.txt": "Code word agreed in person. The word itself is never written here.\n",
    "travel-plan.txt": "Spring trip: train on Friday, market on Saturday, home Sunday.\n",
}

restored = {}  # the fresh folder, as a dict of name -> restored content
for name in MANIFEST:
    restored[name] = BACKUP[name]

ok, failed, ok_bytes, total_bytes = [], [], 0, 0
for name, (size, checksum) in MANIFEST.items():
    data = restored[name].encode()
    total_bytes += size
    if len(data) == size and hashlib.sha256(data).hexdigest() == checksum:
        ok.append(name)
        ok_bytes += size
    else:
        failed.append(name)
print("RESTORE: files in manifest:", len(MANIFEST))
print("RESTORE: files restored:", len(restored))
print("RESTORE: verified OK:", len(ok))
print("RESTORE: failed checksum:", len(failed), failed)
print("RESTORE: bytes verified OK:", ok_bytes, "of", total_bytes)
print("RESTORE: verdict:", "RESTORE INCOMPLETE - re-make the backup and test again"
      if failed else "RESTORE VERIFIED")
```

Verified output (run in this pack's authoring run, exactly as written):

```
RESTORE: files in manifest: 6
RESTORE: files restored: 6
RESTORE: verified OK: 5
RESTORE: failed checksum: 1 ['recipe-card.txt']
RESTORE: bytes verified OK: 322 of 383
RESTORE: verdict: RESTORE INCOMPLETE - re-make the backup and test again
```

### 3c. Listing 2 — the guided account-review pass (run exactly as written; output verified)

```python
SAFE_RECOVERY = {"sealed envelope", "manager vault"}
ACCOUNTS = [
    ("email", "unique", "yes", "sealed envelope"),
    ("bank", "unique", "yes", "sealed envelope"),
    ("shopping", "reused", "no", "phone photos"),
    ("social", "reused", "no", "none"),
    ("cloud storage", "unique", "no", "manager vault"),
    ("forum", "reused", "yes", "sealed envelope"),
    ("gym", "unique", "yes", "shared spreadsheet"),
    ("news", "unique", "no", "none"),
    ("library", "unique", "yes", "sealed envelope"),
    ("photo service", "unique", "yes", "manager vault"),
]

flagged, reused, no_passkey, unsafe_recovery = [], [], [], []
for name, password, passkey, recovery in ACCOUNTS:
    needs = False
    if password != "unique":
        reused.append(name); needs = True
    if passkey != "yes":
        no_passkey.append(name); needs = True
    if recovery not in SAFE_RECOVERY:
        unsafe_recovery.append(name); needs = True
    if needs:
        flagged.append(name)
print("REVIEW: accounts reviewed:", len(ACCOUNTS))
print("REVIEW: accounts needing action:", len(flagged), flagged)
print("REVIEW: accounts clean:", len(ACCOUNTS) - len(flagged))
print("REVIEW: reused password:", len(reused), reused)
print("REVIEW: no passkey:", len(no_passkey), no_passkey)
print("REVIEW: recovery not survivable:", len(unsafe_recovery), unsafe_recovery)
```

Verified output (run in this pack's authoring run, exactly as written):

```
REVIEW: accounts reviewed: 10
REVIEW: accounts needing action: 6 ['shopping', 'social', 'cloud storage', 'forum', 'gym', 'news']
REVIEW: accounts clean: 4
REVIEW: reused password: 3 ['shopping', 'social', 'forum']
REVIEW: no passkey: 4 ['shopping', 'social', 'cloud storage', 'news']
REVIEW: recovery not survivable: 4 ['shopping', 'social', 'gym', 'news']
```

### 3d. The two outputs together (the lesson's expected output, per Planning §14)

Planning §14's expected output — "restore verified (screenshot/log), review checklist completed" — is met in its honest form: the restore log (§3b) IS the verification evidence, and on this provided backup its verdict is INCOMPLETE, with the failed file named and the re-make-and-re-test response stated; the learner's own completed run in §3e carries the test through to a VERIFIED verdict on the re-made backup, and that final log is the restore evidence filed. The review checklist (§3c) is completed in full: 10 accounts reviewed, 6 flagged with their reasons tabled (reused password 3, no passkey 4, recovery not survivable 4), 4 clean. A pack that reported this restore as "verified" would be teaching the exact overclaim the course's honesty rule forbids; the log's own verdict line governs, on screen and in the narration.

### 3e. The learner's run sheet (shown in C8; repo-bound)

1. Run the restore test on the provided practice backup; reproduce the log yourself (6 in manifest; 6 restored; 5 verified OK; 1 failed — recipe-card.txt; 322 of 383 bytes verified OK; verdict INCOMPLETE).
2. Complete the fix the log demands: preserve the failed file and the log, re-make the practice backup from the provided originals, and re-run the test until the verdict reads RESTORE VERIFIED. Keep that final log — it is your restore evidence.
3. Run the account-review pass and write your dated checklist from its flags: the 6 accounts needing action, each with its reasons, in the order you would fix them (accounts failing all three questions first).
Expected output: the learner's restore log (final verdict VERIFIED, after the honest INCOMPLETE first run and the re-make) plus the completed review checklist. A folder screenshot showing six filenames with no verification log fails the sheet: the verdict is the evidence, not the file listing.

---
