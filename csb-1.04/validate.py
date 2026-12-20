import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

out = run("recordings_inventory.py")
assert "Public clips: 5 | private clips: 1" in out, out
assert "Public seconds: 394 | clips of at least ten seconds: 4" in out, out
out = run("protocol_and_ladder.py")
assert "Flowchart steps: 7 | first step: stop | money step: money_both" in out, out
assert "Ladder rungs: 6 | weakest: sounds right | strongest: code word + callback" in out, out
assert "((True, True), True)" in out and "((False, False), False)" in out, out
out = run("analysis/transcript_analysis.py")
assert "Clip A: real | words 25 | duration 11s | pace 136.4 wpm | pauses 2" in out, out
assert "Clip C: real | words 25 | duration 9s | pace 166.7 wpm | pauses 3" in out, out
assert "real: clips 3 | total pauses 7 | pace spread 40.7 wpm" in out, out
assert "synthetic: clips 3 | total pauses 0 | pace spread 2.2 wpm" in out, out
out = run("analysis/provenance_check.py")
assert "Clip F: synthetic | provenance 0 of 4" in out, out
assert "Clip C: real | provenance 3 of 4 | missing: edit_history" in out, out
assert "real: provenance fields present 11 of 12" in out, out
assert "synthetic: provenance fields present 3 of 12" in out, out
out = run("analysis/protocol_builder.py")
assert out.count("Protocol completeness: 2 of 5") == 1, out
assert out.count("Protocol completeness: 5 of 5") == 1, out
assert out.count("MISS ") == 3, out
out = run("tutorial/inventory.py")
assert "public: 5 | private: 1" in out, out
assert "public seconds: 313" in out, out
assert "public clips at least ten seconds: 4" in out, out
out = run("tutorial/tally.py")
assert "specimen: (2, 'rewatch" in out, out
assert "model: (10, 'ready" in out, out
assert "mixed: (8, 'fix the named gaps" in out, out

rows = list(csv.DictReader(open("recordings.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, len(rows)
assert sum(int(r["seconds"]) for r in rows if r["access"] == "public") == 394
rows = list(csv.DictReader(open("clone-pipeline.csv", newline="", encoding="utf-8")))
assert len(rows) == 4, len(rows)
rows = list(csv.DictReader(open("verification-flowchart.csv", newline="", encoding="utf-8")))
assert len(rows) == 7 and rows[0]["box"].startswith("STOP"), rows
assert "MONEY BRANCH" in rows[4]["box"], rows[4]
rows = list(csv.DictReader(open("evidence-ladder.csv", newline="", encoding="utf-8")))
assert len(rows) == 6 and rows[0]["evidence"] == "It sounds right", rows
assert rows[5]["evidence"].startswith("Code word given AND callback"), rows[5]
rows = list(csv.DictReader(open("tutorial/recordings.csv", newline="", encoding="utf-8")))
assert len(rows) == 6, len(rows)
assert sum(int(r["seconds"]) for r in rows if r["access"] == "public") == 313
print("CSB 1.04 validate OK")
