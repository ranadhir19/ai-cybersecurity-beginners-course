import csv, os, subprocess, sys
from collections import Counter

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout


out = run("findings.py")
assert "findings tabled: 8" in out, out
assert "critical: 2 high: 3 medium: 2 low: 1" in out, out
assert "in the logs: 2" in out, out
assert "critical findings: ['F1', 'F2']" in out, out

out = run("threats_and_pins.py")
assert "threats ranked: 5 ['T1', 'T2', 'T3', 'T4', 'T5']" in out, out
assert "ranks in order: [1, 2, 3, 4, 5]" in out, out
assert "step 2: allowlist on the public edge answers T3 (open endpoint)" in out, out
assert "step 3: rate limit on the counting desk inside the server answers T2 (cost runaway)" in out, out
assert "step 4: server-side key in environment variables on the model boundary answers T1 (leaked key)" in out, out
assert "step 5: safe logging on where the record is written answers T4 (secrets in the logs)" in out, out
assert "step 6: spend alert on the watch beneath the road answers T5 (late discovery)" in out, out
assert "pins: 5 path steps: [2, 3, 4, 5, 6]" in out, out
assert "every threat pinned exactly once: True" in out, out
assert "pin control matches threat control: True" in out, out

out = run("lab/before_demo.py")
assert "BEFORE: calls accepted: 7 of 7" in out, out
assert "BEFORE: log lines containing the key: 7" in out, out
assert "BEFORE: log lines storing a full prompt: 7" in out, out

out = run("lab/after_demo.py")
assert "AFTER: probes: 9 answered: 7 refused: 2" in out, out
assert "AFTER: refused not allowlisted: 1 refused rate limit: 1" in out, out
assert "AFTER: log lines containing the key: 0" in out, out
assert "AFTER: log lines storing a full prompt: 0" in out, out
assert "AFTER: calls per caller: {'nia': 1, 'sam': 5, 'priya': 1}" in out, out

out = run("lab/harden_demo.py")
assert "BEFORE: calls accepted: 7 of 7" in out, out
assert "AFTER: probes: 9 answered: 7 refused: 2" in out, out

out = run("tutorial/prelaunch_checklist.py")
assert "checks run: 8" in out, out
assert "findings to file: 8" in out, out
assert "by severity: critical 2 high 3 medium 2 low 1" in out, out
assert "filing order: ['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8']" in out, out
assert "account-settings findings (not code): ['F4']" in out, out
assert "log findings: ['F6', 'F7']" in out, out
assert "jonas: (1, 0, 1, 2, 'rewatch')" in out, out
assert "model: (4, 3, 3, 10, 'ready')" in out, out
assert "mixed: (3, 2, 2, 7, 'fix-the-gaps')" in out, out

rows = list(csv.DictReader(open("findings.csv", newline="", encoding="utf-8")))
assert len(rows) == 8, rows
assert Counter(r["severity"] for r in rows) == {"critical": 2, "high": 3, "medium": 2, "low": 1}, rows

rows = list(csv.DictReader(open("threats.csv", newline="", encoding="utf-8")))
assert len(rows) == 5, rows
assert [int(r["rank"]) for r in rows] == [1, 2, 3, 4, 5], rows

rows = list(csv.DictReader(open("pins.csv", newline="", encoding="utf-8")))
assert len(rows) == 5, rows
assert [int(r["step"]) for r in rows] == [2, 3, 4, 5, 6], rows

print("CSB 3.03 validate OK")
