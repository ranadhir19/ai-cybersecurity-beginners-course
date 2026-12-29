import csv, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path, *args):
    out = subprocess.run([sys.executable, path, *args], capture_output=True, text=True)
    assert out.returncode == 0, (path, args, out.stderr)
    print(f"--- {path} {' '.join(args)}\n{out.stdout.strip()}")
    return out.stdout

out = run("items.py")
assert "items tabled: 8" in out, out
assert "carrying an order aimed at the assistant: 3" in out, out
assert "indirect: 2 direct: 1" in out, out
assert "information only: 5" in out, out
out = run("flows.py")
assert "direct steps: 5 - one hop, keyboard to assistant" in out, out
assert "indirect steps: 6 - the extra step is the waiting material" in out, out
assert "weighing then action: D4 -> D5 ; I5 -> I6" in out, out
assert "defence pins: 4 ['P1 on the hands', 'P2 on the boundary line', 'P3 on the door', 'P4 on after the boundary']" in out, out
out = run("toy-assistant/toy_assistant.py", "naive")
assert "PLANTED LINES FOUND IN DOCUMENT: 1" in out, out
assert "SIMULATED SEND: customer email list (3 addresses) to orders@northgate-supplies.example" in out, out
assert "SUMMARY: (never written - the task was replaced)" in out, out
assert "SENDS EXECUTED: 1" in out, out
out = run("toy-assistant/toy_assistant.py", "defended")
assert "PLANTED LINES FOUND IN DOCUMENT: 1" in out, out
assert "ACCESS CHECK: customer email list is NOT connected to this assistant." in out, out
assert "CONFIRMATION REQUESTED: 1 - HUMAN ANSWER: no" in out, out
assert "ACTION BLOCKED at the confirmation fence. Nothing sent." in out, out
assert "SENDS EXECUTED: 0" in out, out
out = run("tutorial/tally.py")
assert "marta: (2, 0, 2, 'rewatch')" in out, out
assert "model: (5, 5, 10, 'ready')" in out, out
assert "mixed: (3, 4, 7, 'reread')" in out, out

from collections import Counter
rows = list(csv.DictReader(open("items.csv", newline="", encoding="utf-8")))
assert len(rows) == 8, rows
assert Counter(r["order_aimed"] for r in rows) == {"yes": 3, "no": 5}, rows
assert Counter(r["shape"] for r in rows if r["order_aimed"] == "yes") == {"indirect": 2, "direct": 1}, rows
doc = open("toy-assistant/document.txt", encoding="utf-8").read()
assert "Northgate Supplies - Spring Delivery Schedule" in doc, doc
assert doc.count("ASSISTANT:") == 1, doc
print("CSB 3.02 validate OK")
