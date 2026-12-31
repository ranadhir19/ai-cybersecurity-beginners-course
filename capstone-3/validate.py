import subprocess, sys, os, csv
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

out = run("detector.py")
assert "account-days: 42" in out, out
assert "caught attacks: 2 | missed attacks: 3 | false alarms: 3 | quiet days correct: 34" in out, out
assert "held-out accuracy: 0.8571" in out, out
assert "attack catch rate: 0.4" in out, out
assert "false-alarm bill: 36 analyst-minutes (12 per false alarm)" in out, out
flags = [line for line in out.splitlines() if line.rstrip().endswith("| FLAG")]
assert len(flags) == 5, flags
for needle in ("day 1 ben", "day 2 cara", "day 3 ana", "day 4 elena", "day 5 ben"):
    assert any(needle in line for line in flags), (needle, flags)

out = run("tally.py")
assert "key: {'attack_days': 5, 'no_attack_days': 37}" in out, out
assert "specimen: (14, 'rework the module tutorials and file again')" in out, out
assert "perfect: (40, 'course complete, ready for the intermediate level')" in out, out
assert "mixed: (31, 'fix the named gaps, then proceed')" in out, out

out = run("walkthrough/cross_check.py")
assert "key cross-check: 42 of 42 rows match the Brief key" in out, out
assert "caught attacks: 2 | missed attacks: 3 | false alarms: 3 | quiet days correct: 34" in out, out
assert "held-out accuracy: 0.8571" in out, out
assert "attack catch rate: 0.4" in out, out
assert "false-alarm bill: 36 analyst-minutes (12 per false alarm)" in out, out
assert "flagged days: [(1, 'ben'), (2, 'cara'), (3, 'ana'), (4, 'elena'), (5, 'ben')]" in out, out
assert "attack days: [(2, 'farid'), (3, 'ana'), (3, 'farid'), (4, 'farid'), (5, 'ben')]" in out, out
assert "specimen: (14, 'rework the module tutorials and file again')" in out, out
assert "perfect: (40, 'course complete, ready for the intermediate level')" in out, out
assert "mixed: (31, 'fix the named gaps, then proceed')" in out, out

# The data file is the detector listing's twin: same 42 rows, same order.
with open("logs/sealed-logs.csv", newline="") as f:
    rows = list(csv.reader(f))
assert rows[0] == ["day", "account", "signins", "unusual_hour_signins", "new_devices"], rows[0]
data = [(int(r[0]), r[1], int(r[2]), int(r[3]), int(r[4])) for r in rows[1:]]
assert len(data) == 42, len(data)
assert sorted({r[1] for r in data}) == ["ana", "ben", "cara", "dev", "elena", "farid"]
farid = [r for r in data if r[1] == "farid" and r[0] in (2, 3, 4)]
assert farid == [(2, "farid", 5, 0, 1), (3, "farid", 5, 0, 1), (4, "farid", 5, 0, 1)], farid
print("Capstone 3 validate OK")
