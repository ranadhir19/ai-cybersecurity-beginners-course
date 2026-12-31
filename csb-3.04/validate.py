import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path, *args):
    out = subprocess.run([sys.executable, path, *args], capture_output=True, text=True)
    assert out.returncode == 0, (path, args, out.stderr)
    print(f"--- {path} {' '.join(args)}\n{out.stdout.strip()}")
    return out.stdout

out = run("playbook.py")
assert "playbook sections: 4" in out, out
assert "sections written: 4" in out, out
assert "rhythm habits: 6" in out, out
assert "weekly: 1 monthly: 1 quarterly: 4" in out, out
assert "quarterly habits: ['Review accounts', 'Rehearse the incident hour', 'Check recovery codes are reachable', 'Review public recordings and posts']" in out, out
out = run("timeline.py")
assert "incident hour order: ['contain', 'preserve', 'report', 'recover']" in out, out
assert "order is the fixed order: True" in out, out
assert "actions pinned: {'contain': 2, 'preserve': 3, 'report': 2, 'recover': 4}" in out, out
assert "playbook sections: 4 ['Accounts from CSB 1.02 Part 4', 'Data rules from CSB 3.01 Part 4', 'Verification protocol from CSB 1.04 Part 4', 'Incident hour from CSB 3.04 Part 1']" in out, out
assert "rhythm habits: 6 weekly: 1 monthly: 1 quarterly: 4" in out, out
out = run("lab/restore_and_review.py")
assert "RESTORE: files restored: 6" in out, out
assert "RESTORE: verified OK: 5" in out, out
assert "RESTORE: failed checksum: 1 ['recipe-card.txt']" in out, out
assert "RESTORE: bytes verified OK: 322 of 383" in out, out
assert "RESTORE: verdict: RESTORE INCOMPLETE" in out, out
assert "REVIEW: accounts reviewed: 10" in out, out
assert "REVIEW: accounts needing action: 6" in out, out
assert "REVIEW: reused password: 3" in out, out
assert "REVIEW: no passkey: 4" in out, out
assert "REVIEW: recovery not survivable: 4" in out, out
out = run("tutorial/rehearsal_tally.py")
assert "incident hour order: ['contain', 'preserve', 'report', 'recover']" in out, out
assert "order is the fixed order: True" in out, out
assert "actions per verb: {'contain': 3, 'preserve': 4, 'report': 2, 'recover': 4}" in out, out
assert "nadia: (1, 0, 0, 1, 2, 'rewatch')" in out, out
assert "model: (3, 3, 2, 2, 10, 'ready')" in out, out
assert "mixed: (2, 2, 1, 1, 6, 'fix-the-gaps')" in out, out

from collections import Counter
rows = list(csv.DictReader(open("playbook.csv", newline="", encoding="utf-8")))
assert len(rows) == 4, rows
assert [r["section"] for r in rows] == ["Accounts", "Data rules", "Verification protocol", "Incident hour"], rows
assert all(r["state"] == "written" for r in rows), rows
rows = list(csv.DictReader(open("rhythm.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, rows
assert Counter(r["rhythm"] for r in rows) == {"weekly": 1, "monthly": 1, "quarterly": 4}, rows
print("CSB 3.04 validate OK")
