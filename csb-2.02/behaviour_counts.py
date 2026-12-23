# Provided data only: ten fictional programs watched in a sandbox,
# written for this course. Never live malware: behaviour flags only.
# Features: rapid_file_changes, contacts_unknown_address,
# watches_keystrokes, copies_itself, hides_from_process_list,
# label (the true answer, supplied for this lesson only).
programs = [
    ("Notes app",        False, False, False, False, False, "benign"),
    ("Backup tool",      True,  False, False, False, False, "benign"),
    ("Mod manager",      False, True,  False, False, False, "benign"),
    ("Dictation tool",   False, False, True,  False, False, "benign"),
    ("Photo editor",     False, False, False, False, False, "benign"),
    ("Invoice helper",   True,  True,  False, False, False, "malicious"),
    ("Free game",        False, True,  True,  False, False, "malicious"),
    ("Folder crawler",   True,  False, False, True,  False, "malicious"),
    ("Cracked utility",  False, True,  False, False, True,  "malicious"),
    ("Trojan updater",   False, True,  True,  False, True,  "malicious"),
]

benign = [p for p in programs if p[6] == "benign"]
malicious = [p for p in programs if p[6] == "malicious"]
rapid = [p for p in programs if p[1]]
one_flag = [p for p in programs if sum(p[1:6]) == 1]
two_plus = [p for p in programs if sum(p[1:6]) >= 2]
print("Benign:", len(benign), "| malicious:", len(malicious))
print("Rapid file changes:", len(rapid))
print("Exactly one flag:", len(one_flag), "| all benign:", all(p[6] == "benign" for p in one_flag))
print("Two or more flags:", len(two_plus), "| all malicious:", all(p[6] == "malicious" for p in two_plus))
