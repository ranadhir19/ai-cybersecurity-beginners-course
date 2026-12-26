import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

def run_combined(paths):
    # two_lines.py is filmed/run after rate_rule.py in the same session and
    # reuses its mix_a and mix_b; run the two files concatenated, exactly
    # as the pack prescribes.
    src = "".join(open(p, encoding="utf-8").read() for p in paths)
    out = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True)
    assert out.returncode == 0, (paths, out.stderr)
    print(f"--- {' + '.join(paths)}\n{out.stdout.strip()}")
    return out.stdout

out = run("windows.py")
assert "Total windows: 12" in out, out
assert "Total knocks: 75" in out, out
assert "Quiet windows: 10 | quiet knocks: 29" in out, out
assert "Flagged windows: 2 | first: ['M06', 'M11']" in out, out
assert "Knocks inside flagged windows: 46" in out, out
out = run("windows_ledger.py")
assert "Checking both flags costs: 10 analyst-minutes" in out, out
assert "Twenty false alarms cost: 100 analyst-minutes" in out, out
out = run("firewall/engine.py")
lines = out.strip().splitlines()
assert len(lines) == 19, lines
assert lines[0] == "P01 09:00 port 443 TCP -> ALLOW", lines[0]
assert lines[13] == "P14 09:06 port 443 UDP -> BLOCK", lines[13]
assert "Logged decisions: 16" in out and "Allowed: 10" in out and "Blocked: 6" in out, out
out = run("firewall/rate_rule.py")
assert "Mix A total knocks: 75" in out, out
assert "Mix A flagged: [('M06', 27), ('M11', 19)]" in out, out
assert "Mix B total knocks: 69" in out, out
assert "Mix B flagged: [('B05', 18), ('B09', 12)]" in out, out
assert "All flags: 4 | true flags: 2 | false alarms: 2" in out, out
assert "False alarms: [('M11', 19), ('B09', 12)]" in out, out
assert "Checking all flags costs: 20 analyst-minutes" in out, out
assert "False-alarm cost: 10 analyst-minutes" in out, out
out = run_combined(["firewall/rate_rule.py", "firewall/two_lines.py"])
assert "Windows: 24 | total: 144" in out, out
assert "Mean: 6 | population stdev: 6.26" in out, out
assert "Mean + 2 stdev line: 18.52" in out, out
assert "Simple-stats flags (above line): [27, 19]" in out, out
assert "Median: 4.0 | MAD: 1.0" in out, out
assert "Median + 5 MAD line: 9.0" in out, out
assert "Isolation-style flags (above line): [27, 19, 18, 12]" in out, out
out = run("tutorial/key.py")
assert "Anomalies: 4" in out, out
assert "Attacks: 2 | Tuesdays: 1 | Unsettleable: 1" in out, out
assert "Keyed verdicts: [('A1', 'attack'), ('A2', 'tuesday'), ('A3', 'unsettleable'), ('A4', 'attack')]" in out, out
assert "Checking all flags costs: 20 analyst-minutes" in out, out
assert "Marks available: 8 verdict + 4 settling evidence = 12" in out, out
out = run("tutorial/tally.py")
assert "specimen: (4, 'rewatch" in out, out
assert "model: (12, 'ready" in out, out
assert "mixed: (9, 'fix the gaps, then file it')" in out, out

rows = list(csv.DictReader(open("windows.csv", newline="", encoding="utf-8")))
assert len(rows) == 12 and sum(int(r["knocks"]) for r in rows) == 75, rows
assert [r["window"] for r in rows if int(r["knocks"]) > 10] == ["M06", "M11"]
rows = list(csv.DictReader(open("mix-b.csv", newline="", encoding="utf-8")))
assert len(rows) == 12 and sum(int(r["knocks"]) for r in rows) == 69, rows
assert [r["window"] for r in rows if int(r["knocks"]) > 10] == ["B05", "B09"]
rows = list(csv.DictReader(open("packets.csv", newline="", encoding="utf-8")))
assert len(rows) == 16 and rows[0]["packet"] == "P01" and rows[-1]["packet"] == "P16", rows
allowed = {(443, "TCP"), (80, "TCP"), (53, "UDP")}
dec = ["ALLOW" if (int(r["port"]), r["protocol"]) in allowed else "BLOCK" for r in rows]
assert dec.count("ALLOW") == 10 and dec.count("BLOCK") == 6, dec
print("CSB 2.04 validate OK")
