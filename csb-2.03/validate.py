import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

def run_combined(paths):
    # annotations.py is filmed/run after sorting.py in the same session and
    # reuses its ordered and quadrant(); run the two files concatenated,
    # exactly as the pack prescribes.
    src = "".join(open(p, encoding="utf-8").read() for p in paths)
    out = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True)
    assert out.returncode == 0, (paths, out.stderr)
    print(f"--- {' + '.join(paths)}\n{out.stdout.strip()}")
    return out.stdout

out = run("alert_counts.py")
assert "Total alerts: 8" in out, out
assert "High severity: 4" in out, out
assert "High confidence: 3" in out, out
assert "Both high: 2 | first: ['A1', 'A2']" in out, out
assert "High severity without high confidence: 2" in out, out
out = run("quadrant.py")
for line in ("A1 -> act now", "A2 -> act now", "A3 -> watch or batch", "A4 -> watch or batch",
             "A5 -> check first", "A6 -> check first", "A7 -> watch or batch", "A8 -> routine work",
             "act now: 2", "check first: 2", "routine work: 1", "watch or batch: 3",
             "Bramble alert 2417 -> check first"):
    assert line in out, (line, out)
out = run("triage/sorting.py")
assert "act now: 3" in out and "check first: 3" in out and "routine work: 1" in out and "watch or batch: 5" in out, out
assert "order: ['Q01', 'Q09', 'Q03', 'Q02', 'Q06', 'Q04', 'Q05', 'Q08', 'Q11', 'Q10', 'Q07', 'Q12']" in out, out
out = run_combined(["triage/sorting.py", "triage/annotations.py"])
lines = [l for l in out.splitlines() if " | " in l]
assert len(lines) == 12, lines
assert lines[0].startswith("Q01 | act now | ACT:"), lines[0]
assert lines[-1].startswith("Q12 | watch or batch | MERGED INTO Q07:"), lines[-1]
assert "annotated: 12 of 12" in out, out
out = run("tutorial/ordering.py")
assert "act now: 3" in out and "check first: 3" in out and "routine work: 2" in out and "watch or batch: 4" in out, out
assert "order: ['R01', 'R03', 'R02', 'R04', 'R06', 'R05', 'R07', 'R08', 'R09', 'R11', 'R10', 'R12']" in out, out
lines = [l for l in out.splitlines() if " | " in l]
assert len(lines) == 12, lines
assert lines[0].startswith("R01 | act now | ACT:"), lines[0]
assert lines[-1].startswith("R12 | watch or batch | MERGED INTO R10:"), lines[-1]
assert "annotated: 12 of 12" in out, out
out = run("tutorial/tally.py")
assert "specimen: (2, 'rewatch" in out, out
assert "model: (10, 'ready" in out, out
assert "mixed: (7, 'fix the gaps, then file it')" in out, out

rows = list(csv.DictReader(open("alerts.csv", newline="", encoding="utf-8")))
assert len(rows) == 8, len(rows)
assert sum(1 for r in rows if int(r["severity"]) >= 4) == 4
assert sum(1 for r in rows if r["confidence"] == "high") == 3
assert sum(1 for r in rows if int(r["severity"]) >= 4 and r["confidence"] == "high") == 2
rows = list(csv.DictReader(open("queue-part3.csv", newline="", encoding="utf-8")))
assert len(rows) == 12 and rows[0]["id"] == "Q01" and rows[-1]["id"] == "Q12", rows
rows = list(csv.DictReader(open("queue-part4.csv", newline="", encoding="utf-8")))
assert len(rows) == 12 and rows[0]["id"] == "R01" and rows[-1]["id"] == "R12", rows
assert sum(1 for r in rows if int(r["severity"]) >= 4 and r["confidence"] == "high") == 3
print("CSB 2.03 validate OK")
