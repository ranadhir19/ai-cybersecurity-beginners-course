#!/usr/bin/env python3
"""Validate the TLS handshake companion material: required files present
and non-empty, repo URL correct, all three transcripts carry their
deciding steps, no placeholders, no ASCII angle brackets in the docs."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/ai-cybersecurity-beginners-course"
REQUIRED = ["README.md", "transcripts.md", "answer_key.md"]
TRANSCRIPT_MARKERS = {
    "Transcript A": ["ClientHello", "ServerHello", "CertificateVerify",
                     "Finished"],
    "Transcript B": ["ClientHello", "ServerHello", "Finished"],
    "Transcript C": ["ClientHello", "ServerHello", "CertificateVerify",
                     "continue anyway"],
}
def main():
    ok = True
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists() or p.stat().st_size == 0:
            print("FAIL missing/empty:", rel); ok = False
    text = ""
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".py", ".txt"):
            text += p.read_text(encoding="utf-8", errors="ignore") + "\n"
    if REPO_URL not in text:
        print("FAIL repo URL not found:", REPO_URL); ok = False
    transcripts = (HERE / "transcripts.md").read_text(
        encoding="utf-8", errors="ignore") if (HERE / "transcripts.md").exists() else ""
    for name, markers in TRANSCRIPT_MARKERS.items():
        if name not in transcripts:
            print("FAIL transcript missing:", name); ok = False; continue
        section = transcripts.split(name, 1)[1].split("## Transcript")[0]
        for m in markers:
            if m not in section:
                print("FAIL marker missing:", name, "->", m); ok = False
    for marker in ("TODO_"+"PLACEHOLDER", "Lorem "+"ipsum", "XXX_"+"REPLACE_ME"):
        if marker in text: print("FAIL placeholder marker:", marker); ok = False
    body = "".join(p.read_text(encoding="utf-8", errors="ignore")
                   for p in HERE.rglob("*.md"))
    if "<" in body or ">" in body:
        print("FAIL ASCII angle bracket in markdown"); ok = False
    print("VALIDATE:", "PASS" if ok else "FAIL")
    return 0 if ok else 1
if __name__ == "__main__":
    sys.exit(main())
