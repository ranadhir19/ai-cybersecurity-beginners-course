"""CSB 3.04 Part 3 lab — a real restore test on provided practice data
plus a guided account-review pass over a provided fictional account table.
All files, accounts and records are fictional provided data; no network,
no real backup, no real account is touched.
Run: python3 restore_and_review.py — prints the restore log and the
review checklist flags."""
import hashlib

# LISTING 1: the restore test. MANIFEST records, for each practice file,
# the size and SHA-256 checksum taken when the backup was made. BACKUP
# holds the bytes actually stored in the practice backup. Restoring
# means copying BACKUP into a fresh folder (here, a fresh dict standing
# in for that folder) and checking every restored file against MANIFEST.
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

# LISTING 2: the guided account-review pass. Each provided fictional
# account is tabled with three facts: whether its password is unique,
# whether a passkey is enrolled, and where its recovery codes are kept.
# An account needs action if any one of the three fails the playbook's
# accounts section (CSB 1.02 Part 4): unique password in a manager,
# passkey where offered, recovery codes stored somewhere survivable.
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
