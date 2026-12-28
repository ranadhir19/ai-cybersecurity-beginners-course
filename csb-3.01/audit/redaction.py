import re
# Run after the audit listing, in the same session: samples is reused.
rules = [
 (re.compile(r"[\w.]+@[\w.]+"), "[CUSTOMER EMAIL]"),
 (re.compile(r"#\d{5}\b"), "[ORDER NUMBER]"),
 (re.compile(r"\b555-\d{4}\b"), "[PHONE]"),
 (re.compile(r"\b\d+ (?:Willow Street|Harbour Lane)\b"), "[HOME ADDRESS]"),
 (re.compile(r"(?:password is|key is) [A-Za-z0-9-]+"), "[SECRET - NEVER PASTE]"),
 (re.compile(r"medical limit, no lifting after surgery"), "[PRIVATE NOTE - REMOVED]"),
 (re.compile(r"Ana Ruiz|Tom Bell|Priya Nair|Dev Shah|Priya"), "[NAME]"),
]
for name, text in samples:
    safe = text
    for pat, repl in rules:
        safe = pat.sub(repl, safe)
    changed = safe != text
    print(name, "->", "REWRITTEN" if changed else "UNCHANGED")
    print("  safe:", safe)
