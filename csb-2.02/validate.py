import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

def run_combined(paths):
    # citations.py is filmed/run after classifier.py in the same session and
    # reuses its weights/score()/predict()/test; run the two files
    # concatenated, exactly as the pack prescribes.
    src = "".join(open(p, encoding="utf-8").read() for p in paths)
    out = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True)
    assert out.returncode == 0, (paths, out.stderr)
    print(f"--- {' + '.join(paths)}\n{out.stdout.strip()}")
    return out.stdout

out = run("behaviour_counts.py")
assert "Benign: 5 | malicious: 5" in out, out
assert "Rapid file changes: 3" in out, out
assert "Exactly one flag: 3 | all benign: True" in out, out
assert "Two or more flags: 5 | all malicious: True" in out, out
out = run("two_views.py")
assert "Invoice helper | signature view: no match on the known-bad list | behaviour flags: 2 | two-or-more pattern | true label: malicious" in out, out
assert "Backup tool | signature view: no match on the known-bad list | behaviour flags: 1 | one-flag-or-fewer pattern | true label: benign" in out, out
out = run("classifier/classifier.py")
assert "weights: {'rapid_file_changes': 1, 'contacts_unknown_address': 2, 'watches_keystrokes': 0, 'copies_itself': 1, 'hides_from_process_list': 1}" in out, out
assert "training scores: benign [0, 1, 0] | malicious [3, 2, 3]" in out, out
assert "threshold: 1.5" in out, out
assert "train: 6 of 6 (memory, not skill)" in out, out
assert "blocked malicious: 2 | delivered malicious: 0 | blocked benign: 1 | delivered benign: 1" in out, out
assert "held-out accuracy: 0.75" in out, out
out = run_combined(["classifier/classifier.py", "classifier/citations.py"])
citations = [l for l in out.splitlines() if "carried by:" in l]
assert citations == [
    "Mod manager | score 2 | verdict malicious | true benign | carried by: contacts_unknown_address (2)",
    "Photo editor | score 0 | verdict benign | true benign | carried by: no flags present",
    "Free game | score 2 | verdict malicious | true malicious | carried by: contacts_unknown_address (2), watches_keystrokes (0)",
    "Trojan updater | score 3 | verdict malicious | true malicious | carried by: contacts_unknown_address (2), watches_keystrokes (0), hides_from_process_list (1)",
], citations
out = run("tutorial/six_month_table.py")
assert "Jan | accuracy 93.0 | missed 8 | blocked benign 6 | golden 95.0 | rows with any flag 78.0 | slow-start misses 1 of 8" in out, out
assert "May | accuracy 68.5 | missed 56 | blocked benign 7 | golden 70.0 | rows with any flag 41.0 | slow-start misses 12 of 56" in out, out
assert "Jun | accuracy 68.5 | missed 55 | blocked benign 8 | golden 70.0 | rows with any flag 42.0 | slow-start misses 13 of 55" in out, out
assert "Jan-Apr slide: 93.0 -> 87.0 | Apr->May step: 18.5" in out, out
assert "May misses not slow-start: 44" in out, out
out = run("tutorial/tally.py")
assert "specimen: (2, 'rewatch" in out, out
assert "model: (10, 'ready" in out, out
assert "mixed: (6, 'fix the gaps, then file it')" in out, out

rows = list(csv.DictReader(open("programs.csv", newline="", encoding="utf-8")))
assert len(rows) == 10, len(rows)
assert sum(1 for r in rows if r["label"] == "benign") == 5
assert sum(1 for r in rows if r["label"] == "malicious") == 5
flags = ["rapid_file_changes", "contacts_unknown_address", "watches_keystrokes", "copies_itself", "hides_from_process_list"]
def nflags(r): return sum(1 for f in flags if r[f] == "True")
assert sum(1 for r in rows if r["rapid_file_changes"] == "True") == 3
assert sum(1 for r in rows if nflags(r) == 1) == 3
assert all(r["label"] == "benign" for r in rows if nflags(r) == 1)
assert sum(1 for r in rows if nflags(r) >= 2) == 5
assert all(r["label"] == "malicious" for r in rows if nflags(r) >= 2)
rows = list(csv.DictReader(open("family-table.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, len(rows)
assert rows[1]["family"] == "Worm", rows[1]
assert rows[5]["family"] == "Ransomware", rows[5]
rows = list(csv.DictReader(open("six-month-results.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, len(rows)
assert rows[0]["accuracy_percent"] == "93.0" and rows[4]["accuracy_percent"] == "68.5"
assert int(rows[4]["missed"]) - int(rows[4]["slow_start_misses"]) == 44
print("CSB 2.02 validate OK")
