import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open("reuse-table.csv", newline="", encoding="utf-8")))
assert len(rows) == 8, len(rows)
out = subprocess.run([sys.executable, "audit_reuse.py"], capture_output=True, text=True)
print(out.stdout.strip())
assert "Accounts listed: 8" in out.stdout and "harbour-lantern-42 x 3" in out.stdout, out.stdout
out2 = subprocess.run([sys.executable, "audit_policy.py"], capture_output=True, text=True)
print(out2.stdout.strip())
assert "total rows audited: 12" in out2.stdout and "['R02', 'R04', 'R07']" in out2.stdout, out2.stdout
print("CSB 1.02 validate OK")
