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
