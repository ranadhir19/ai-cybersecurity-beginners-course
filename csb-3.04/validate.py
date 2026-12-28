import csv, os, subprocess, sys
from collections import Counter

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout


out = run("playbook_summary.py")
assert "playbook sections: 4" in out, out
assert "sections written: 4" in out, out
assert "rhythm habits: 6" in out, out
assert "weekly: 1 monthly: 1 quarterly: 4" in out, out
assert "quarterly habits: ['Review accounts', 'Rehearse the incident hour', 'Check recovery codes are reachable', 'Review public recordings and posts']" in out, out

out = run("timeline_and_playbook.py")
assert "incident hour order: ['contain', 'preserve', 'report', 'recover']" in out, out
assert "order is the fixed order: True" in out, out
assert "actions pinned: {'contain': 2, 'preserve': 3, 'report': 2, 'recover': 4}" in out, out
assert "playbook sections: 4 ['Accounts from CSB 1.02 Part 4', 'Data rules from CSB 3.01 Part 4', 'Verification protocol from CSB 1.04 Part 4', 'Incident hour from CSB 3.04 Part 1']" in out, out
assert "rhythm habits: 6 weekly: 1 monthly: 1 quarterly: 4" in out, out

out = run("lab/restore_test.py")
assert "RESTORE: files in manifest: 6" in out, out
assert "RESTORE: files restored: 6" in out, out
assert "RESTORE: verified OK: 5" in out, out
assert "RESTORE: failed checksum: 1 ['recipe-card.txt']" in out, out
assert "RESTORE: bytes verified OK: 322 of 383" in out, out
assert "RESTORE: verdict: RESTORE INCOMPLETE - re-make the backup and test again" in out, out

out = run("lab/account_review.py")
assert "REVIEW: accounts reviewed: 10" in out, out
assert "REVIEW: accounts needing action: 6 ['shopping', 'social', 'cloud storage', 'forum', 'gym', 'news']" in out, out
assert "REVIEW: accounts clean: 4" in out, out
assert "REVIEW: reused password: 3 ['shopping', 'social', 'forum']" in out, out
assert "REVIEW: no passkey: 4 ['shopping', 'social', 'cloud storage', 'news']" in out, out
assert "REVIEW: recovery not survivable: 4 ['shopping', 'social', 'gym', 'news']" in out, out

out = run("lab/restore_and_review.py")
assert "RESTORE: bytes verified OK: 322 of 383" in out, out
assert "REVIEW: accounts needing action: 6" in out, out

out = run("tutorial/rehearsal_tally.py")
assert "incident hour order: ['contain', 'preserve', 'report', 'recover']" in out, out
assert "order is the fixed order: True" in out, out
assert "actions per verb: {'contain': 3, 'preserve': 4, 'report': 2, 'recover': 4}" in out, out
assert "items preserved before cleanup: 4 ['save the message', 'screenshot the wrong address', 'note the times', 'keep the payment confirmation']" in out, out
assert "report routes named: 2 ['bank - the number on the card', 'email provider - the published route on the playbook page']" in out, out
assert "playbook sections used: 4 ['Accounts from CSB 1.02 Part 4', 'Data rules from CSB 3.01 Part 4', 'Verification protocol from CSB 1.04 Part 4', 'Incident hour from CSB 3.04 Part 1']" in out, out
assert "rhythm evidence filed: 2 ['restore log (Part 3)', 'review checklist (Part 3)']" in out, out
assert "nadia: (1, 0, 0, 1, 2, 'rewatch')" in out, out
assert "model: (3, 3, 2, 2, 10, 'ready')" in out, out
assert "mixed: (2, 2, 1, 1, 6, 'fix-the-gaps')" in out, out

rows = list(csv.DictReader(open("playbook-sections.csv", newline="", encoding="utf-8")))
assert len(rows) == 4, rows
assert all(r["state"] == "written" for r in rows), rows

rows = list(csv.DictReader(open("rhythm-habits.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, rows
assert Counter(r["rhythm"] for r in rows) == {"weekly": 1, "monthly": 1, "quarterly": 4}, rows

rows = list(csv.DictReader(open("incident-hour.csv", newline="", encoding="utf-8")))
assert [r["verb"] for r in rows] == ["contain", "preserve", "report", "recover"], rows

rows = list(csv.DictReader(open("lab/manifest.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, rows

rows = list(csv.DictReader(open("lab/accounts.csv", newline="", encoding="utf-8")))
assert len(rows) == 10, rows

print("CSB 3.04 validate OK")
