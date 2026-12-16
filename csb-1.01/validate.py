#!/usr/bin/env python3
"""Validate the CSB 1.01 companion material: required files present and
non-empty, Python artefacts compile and run with the results the lessons
quote, practice files match the sizes and counts in the Part 3 listing,
repo URL correct, no placeholders."""
import py_compile, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/ai-cybersecurity-beginners-course"
REQUIRED = [
    "README.md", "cost-accounting.md", "exercises.md",
    "week-at-two-desks.csv", "count_phases.py", "five-phase-road.csv",
    "terminal-session/commands.md", "terminal-session/practice-log.txt",
    "terminal-session/practice-note.txt", "terminal-session/shared-draft.txt",
    "terminal-session/transcript-template.md",
    "incident-cards/cards.md", "incident-cards/answer-key.md",
    "incident-cards/tally.py", "incident-cards/verdict-sheet.csv",
]
SIZES = {
    "terminal-session/practice-note.txt": 243,
    "terminal-session/practice-log.txt": 787,
    "terminal-session/shared-draft.txt": 96,
}

def main():
    ok = True
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists() or p.stat().st_size == 0:
            print("FAIL missing/empty:", rel); ok = False
    for rel, size in SIZES.items():
        p = HERE / rel
        if p.exists() and p.stat().st_size != size:
            print("FAIL size:", rel, p.stat().st_size, "expected", size); ok = False
    for p in HERE.rglob("*.py"):
        if p.name == "validate.py":
            continue
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as e:
            print("FAIL compile:", p, e); ok = False
    log = (HERE / "terminal-session/practice-log.txt").read_text(encoding="utf-8")
    for word, want in (("failed", 3), ("changed", 2), ("sign-in ok", 3)):
        got = sum(1 for line in log.splitlines() if word in line)
        if got != want:
            print("FAIL log count:", word, got, "expected", want); ok = False
    out = subprocess.run([sys.executable, "count_phases.py"], cwd=HERE,
                         capture_output=True, text=True)
    if out.returncode != 0 or "Total events logged: 6" not in out.stdout:
        print("FAIL count_phases run:", out.stdout, out.stderr); ok = False
    cards_dir = HERE / "incident-cards"
    sheet = cards_dir / "verdict-sheet.csv"
    original = sheet.read_text(encoding="utf-8")
    try:
        sheet.write_text("card,phase_mark,capability_mark,defence_mark\n"
                         + "".join(f"{i},1,1,2\n" for i in range(1, 7)),
                         encoding="utf-8")
        out = subprocess.run([sys.executable, "tally.py"], cwd=cards_dir,
                             capture_output=True, text=True)
        if out.returncode != 0 or "Total: 24 of 24" not in out.stdout:
            print("FAIL tally run:", out.stdout, out.stderr); ok = False
    finally:
        sheet.write_text(original, encoding="utf-8")
    text = ""
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".py", ".txt", ".csv"):
            text += p.read_text(encoding="utf-8", errors="ignore") + "\n"
    if REPO_URL not in text:
        print("FAIL repo URL not found:", REPO_URL); ok = False
    for marker in ("TODO_" + "PLACEHOLDER", "Lorem " + "ipsum", "XXX_" + "REPLACE_ME"):
        if marker in text:
            print("FAIL placeholder marker:", marker); ok = False
    print("VALIDATE:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
