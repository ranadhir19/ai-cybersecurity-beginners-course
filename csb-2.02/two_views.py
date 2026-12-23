# Provided data only: Part 1's ten fictional programs watched in a
# sandbox, written for this course. Never live malware: flags only.
# Features: rapid_file_changes, contacts_unknown_address,
# watches_keystrokes, copies_itself, hides_from_process_list, label.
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

def behaviour_view(name):
    row = next(p for p in programs if p[0] == name)
    flags = sum(row[1:6])
    pattern = "two-or-more pattern" if flags >= 2 else "one-flag-or-fewer pattern"
    return flags, pattern, row[6]

for name in ("Invoice helper", "Backup tool"):
    flags, pattern, truth = behaviour_view(name)
    print(name, "| signature view: no match on the known-bad list",
          "| behaviour flags:", flags, "|", pattern, "| true label:", truth)
