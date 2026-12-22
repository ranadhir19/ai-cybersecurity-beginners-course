import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

def run_combined(paths):
    # margins.py is filmed/run after classifier.py in the same session and
    # reuses its scores()/predict()/test; run the two files concatenated,
    # exactly as the pack prescribes.
    src = "".join(open(p, encoding="utf-8").read() for p in paths)
    out = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True)
    assert out.returncode == 0, (paths, out.stderr)
    print(f"--- {' + '.join(paths)}\n{out.stdout.strip()}")
    return out.stdout

out = run("count_messages.py")
assert "Spam: 5 | wanted: 5" in out, out
assert "Link lies: 4 | all spam: True" in out, out
assert "Wanted but sender not authorised: 1" in out, out
out = run("matrix_and_threshold.py")
assert "cautious | correct: 183 of 200 | error bill: 400" in out, out
assert "balanced | correct: 189 of 200 | error bill: 460" in out, out
assert "permissive | correct: 169 of 200 | error bill: 1520" in out, out
assert "Balanced accuracy: 0.945" in out, out
assert "Blocked pile: 109 | of which wanted: 100" in out, out
out = run("classifier/classifier.py")
assert "train: 16 of 16 (memory, not skill)" in out, out
assert "blocked spam: 4 | delivered spam: 1 | blocked wanted: 1 | delivered wanted: 4" in out, out
assert "held-out accuracy: 0.8" in out, out
assert "error bill: 70 units" in out, out
assert "wanted | true: spam | please review attached invoice" in out, out
assert "spam | true: wanted | urgent security alert" in out, out
out = run_combined(["classifier/classifier.py", "classifier/margins.py"])
margins = [l for l in out.splitlines() if l.startswith("margin ")]
assert margins == [
    "margin +7.14 | predicted spam | true spam",
    "margin +6.46 | predicted spam | true spam",
    "margin +3.69 | predicted spam | true spam",
    "margin +4.63 | predicted spam | true spam",
    "margin -6.36 | predicted wanted | true wanted",
    "margin -2.31 | predicted wanted | true wanted",
    "margin -1.28 | predicted wanted | true wanted",
    "margin -5.06 | predicted wanted | true wanted",
    "margin -4.29 | predicted wanted | true spam",
    "margin +4.95 | predicted spam | true wanted",
], margins
out = run("tutorial/priced_tables.py")
assert "A bookkeeper {'cautious': 2440, 'balanced': 1080, 'permissive': 520} -> best: permissive" in out, out
assert "B payments {'cautious': 500, 'balanced': 650, 'permissive': 1840} -> best: cautious" in out, out
assert "C club {'cautious': 880, 'balanced': 560, 'permissive': 720} -> best: balanced" in out, out
out = run("tutorial/tally.py")
assert "specimen: (3, 'rewatch" in out, out
assert "model: (12, 'ready" in out, out

rows = list(csv.DictReader(open("messages.csv", newline="", encoding="utf-8")))
assert len(rows) == 10, len(rows)
assert sum(1 for r in rows if r["label"] == "spam") == 5
assert sum(1 for r in rows if r["label"] == "wanted") == 5
assert sum(1 for r in rows if r["link_lies"] == "True") == 4
assert all(r["label"] == "spam" for r in rows if r["link_lies"] == "True")
assert sum(1 for r in rows if r["label"] == "wanted" and r["sender_authorised"] == "False") == 1
rows = list(csv.DictReader(open("feature-table.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, len(rows)
assert rows[1]["feature"] == "Sender authorised for the claimed address", rows[1]
assert rows[3]["value_for_specimen"] == "3", rows[3]
print("CSB 2.01 validate OK")
