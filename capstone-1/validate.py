import subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run(path):
    out = subprocess.run([sys.executable, path], capture_output=True, text=True)
    assert out.returncode == 0, (path, out.stderr)
    print(f"--- {path}\n{out.stdout.strip()}")
    return out.stdout

out = run("tally.py")
assert "key: {'attack': 9, 'no_attack': 3}" in out, out
assert "perfect: (36, 'ready for Module 2')" in out, out
assert "mixed: (30, 'fix the named gaps, then proceed')" in out, out
out = run("walkthrough/family_tally.py")
assert "verdicts: {'attack': 9, 'no attack': 3}" in out, out
assert "family sizes: {'1.01': 2, '1.02': 3, '1.03': 5, '1.04': 3}" in out, out
assert "all 12 specimens family-mapped: True" in out, out
print("Capstone 1 validate OK")
