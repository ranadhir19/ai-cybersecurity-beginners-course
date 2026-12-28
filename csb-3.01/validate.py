import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

def run_combined(paths):
    # redaction.py is filmed/run after audit.py in the same session and
    # reuses its samples; run the two files concatenated, exactly
    # as the pack prescribes.
    src = "".join(open(p, encoding="utf-8").read() for p in paths)
    out = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True)
    assert out.returncode == 0, (paths, out.stderr)
    print(f"--- {' + '.join(paths)}\n{out.stdout.strip()}")
    return out.stdout

out = run("paste_items.py")
assert "Items listed: 9" in out, out
assert "Public: 3" in out, out
assert "Check-first: 3" in out, out
assert "Never-paste: 3" in out, out
assert "Never-paste items: ['Customer list extract with emails', 'Staff rota with phone numbers and medical notes', 'Six application letters from candidates']" in out, out
out = run("document_types.py")
assert "Items listed: 12" in out, out
assert "Public: 4" in out, out
assert "Check-first: 4" in out, out
assert "Never-paste: 4" in out, out
assert "Never-paste items: ['Customer list extract with emails', 'Staff rota with phone numbers and medical notes', 'Six application letters from candidates', 'Password and key list']" in out, out
out = run_combined(["audit/audit.py", "audit/redaction.py"])
assert "A support reply -> email address x2; order number x2" in out, out
assert "B rota announcement -> phone number x2; medical note x2" in out, out
assert "C ranking help -> street address x2" in out, out
assert "D price wording -> no leak pattern found" in out, out
assert "E process note -> no leak pattern found" in out, out
assert "F setup help -> password or key x2" in out, out
assert "Samples audited: 6" in out, out
assert "Total leak patterns found: 12" in out, out
assert "A support reply -> REWRITTEN" in out, out
assert "B rota announcement -> REWRITTEN" in out, out
assert "C ranking help -> REWRITTEN" in out, out
assert "D price wording -> UNCHANGED" in out, out
assert "E process note -> UNCHANGED" in out, out
assert "F setup help -> REWRITTEN" in out, out
assert "Customer [NAME], [CUSTOMER EMAIL], order [ORDER NUMBER]" in out, out
assert "[NAME] has a [PRIVATE NOTE - REMOVED]" in out, out
assert "My demo [SECRET - NEVER PASTE]. The demo [SECRET - NEVER PASTE]." in out, out
out = run("tutorial/key.py")
assert "never-paste entries: 6" in out, out
assert "check-first entries: 4" in out, out
assert "free entries: 4" in out, out
assert "Total entries: 14" in out, out
assert "Named checker: Helen Ward, office manager, same working day" in out, out
assert "Route cases covered: 2" in out, out
assert "Marks available: 4 concrete + 3 checker + 3 route = 10" in out, out
out = run("tutorial/tally.py")
assert "specimen: (2, 'rewatch" in out, out
assert "model: (10, 'ready - file the rules where you actually work')" in out, out
assert "mixed: (7, 'fix the gaps the missing marks name')" in out, out

from collections import Counter
rows = list(csv.DictReader(open("paste-items.csv", newline="", encoding="utf-8")))
assert len(rows) == 9, rows
assert Counter(r["tier"] for r in rows) == {"public": 3, "check-first": 3, "never-paste": 3}, rows
rows = list(csv.DictReader(open("document-types.csv", newline="", encoding="utf-8")))
assert len(rows) == 12, rows
assert Counter(r["tier"] for r in rows) == {"public": 4, "check-first": 4, "never-paste": 4}, rows
print("CSB 3.01 validate OK")
