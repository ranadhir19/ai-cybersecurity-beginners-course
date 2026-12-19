import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

out = run("inspect_links.py")
assert "Specimens: 4 | mismatches: 2" in out, out
out = run("annotation_coverage.py")
assert "Lines annotated: 5 | every lever used: True" in out, out
assert "Public lines traced: 3" in out and "['L1', 'L2', 'L3']" in out, out
out = run("dissection/link_inspection.py")
assert out.count("MISMATCH") == 2 and "no link to inspect" in out, out
out = run("dissection/header_alignment.py")
assert "Specimen 1" in out and "DISAGREE" in out and out.count("AGREE") >= 2, out
out = run("dissection/checklist_builder.py")
assert "Flags on my checklist: 6" in out, out
out = run("tutorial/tally.py")
assert "Keyed phishing: 7 | keyed no attack: 3" in out, out
assert "30, 'ready" in out and "21, 'reread" in out, out

rows = list(csv.DictReader(open("lure-margin.csv", newline="", encoding="utf-8")))
assert len(rows) == 5, len(rows)
rows = list(csv.DictReader(open("footprint-map.csv", newline="", encoding="utf-8")))
assert len(rows) == 3, len(rows)
rows = list(csv.DictReader(open("verification-flowchart.csv", newline="", encoding="utf-8")))
assert len(rows) == 5 and rows[0]["box"].startswith("STOP"), rows
print("CSB 1.03 validate OK")
