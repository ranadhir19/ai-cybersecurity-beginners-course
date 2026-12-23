# Provided data only: Part 1's ten fictional programs watched in a sandbox,
# written for this course. Never live malware: behaviour flags only.
FEATURES = ["rapid_file_changes", "contacts_unknown_address",
            "watches_keystrokes", "copies_itself", "hides_from_process_list"]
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
train = [p for p in programs if p[0] in
         ("Notes app", "Backup tool", "Dictation tool",
          "Invoice helper", "Folder crawler", "Cracked utility")]
test = [p for p in programs if p[0] in
        ("Mod manager", "Photo editor", "Free game", "Trojan updater")]

weights = {}
for i, f in enumerate(FEATURES):
    mal = sum(1 for p in train if p[6] == "malicious" and p[1 + i])
    ben = sum(1 for p in train if p[6] == "benign" and p[1 + i])
    weights[f] = max(0, mal - ben)
print("weights:", weights)

def score(p):
    return sum(weights[f] for i, f in enumerate(FEATURES) if p[1 + i])

benign_scores = [score(p) for p in train if p[6] == "benign"]
malicious_scores = [score(p) for p in train if p[6] == "malicious"]
threshold = (max(benign_scores) + min(malicious_scores)) / 2
print("training scores: benign", benign_scores, "| malicious", malicious_scores)
print("threshold:", threshold)

def predict(p):
    return "malicious" if score(p) > threshold else "benign"

train_correct = sum(1 for p in train if predict(p) == p[6])
print("train:", train_correct, "of", len(train), "(memory, not skill)")
tp = fn = fp = tn = 0
for p in test:
    v = predict(p)
    print(v, "| true:", p[6], "| score", score(p), "|", p[0])
    if p[6] == "malicious" and v == "malicious": tp += 1
    elif p[6] == "malicious": fn += 1
    elif v == "malicious": fp += 1
    else: tn += 1
print("blocked malicious:", tp, "| delivered malicious:", fn,
      "| blocked benign:", fp, "| delivered benign:", tn)
print("held-out accuracy:", (tp + tn) / len(test))
