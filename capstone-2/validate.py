import subprocess, sys, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

out = run("classifier.py")
assert "train: 24 of 24 (memory, not skill)" in out, out
assert "blocked spam: 5 | delivered spam: 1 | blocked wanted: 1 | delivered wanted: 5" in out, out
assert "held-out accuracy: 0.8333333333333334" in out, out
assert "lure catch rate: 0.8333333333333334" in out, out
assert "error bill: 75 units (60 per delivered lure, 15 per eaten wanted)" in out, out
assert "vocab: 141 | training totals: {'spam': 112, 'wanted': 100}" in out, out
margins = re.findall(r"^T\d+ margin ([+-]\d+\.\d+)", out, re.M)
assert margins == ["+7.67", "+6.39", "+4.99", "+4.99", "+6.88", "-5.15", "-6.70", "-1.62", "-1.03", "-5.69", "-4.84", "+3.05"], margins
out = run("tally.py")
assert "key: {'spam': 6, 'wanted': 6}" in out, out
assert "specimen: (17, 'rework the module tutorials and file again')" in out, out
assert "model: (40, 'ready for Module 3')" in out, out
out = run("walkthrough/cross_check.py")
assert "key cross-check: 12 of 12 rows match the Brief key" in out, out
assert "blocked spam: 5 | delivered spam: 1 | blocked wanted: 1 | delivered wanted: 5" in out, out
assert "held-out accuracy: 0.8333333333333334" in out, out
assert "lure catch rate: 0.8333333333333334" in out, out
assert "error bill: 75 units (60 per delivered lure, 15 per eaten wanted)" in out, out
assert "traps: ['T6', 'T12']" in out, out
assert "specimen: (17, 'rework the module tutorials and file again')" in out, out
assert "model: (40, 'ready for Module 3')" in out, out
print("Capstone 2 validate OK")
