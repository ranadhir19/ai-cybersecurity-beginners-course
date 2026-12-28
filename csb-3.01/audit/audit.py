import re
samples = [
 ("A support reply", "Please soften this reply. Customer Ana Ruiz, ana.ruiz@examplemail.com, order #48152, and customer Tom Bell, tom.bell@examplemail.com, order #48153, are still waiting."),
 ("B rota announcement", "Turn this rota into an announcement. Priya Nair 555-0142 works Monday. Dev Shah 555-0197 works Tuesday. Note: Priya has a medical limit, no lifting after surgery."),
 ("C ranking help", "Rank these two letters. One applicant lives at 14 Willow Street and explained a career gap. The other lives at 9 Harbour Lane and listed two past jobs."),
 ("D price wording", "Improve the wording of our published price list. The spring clean costs forty dollars and the deep clean costs sixty dollars. Both prices are already public."),
 ("E process note", "Summarise this internal process note. Staff check the shared inbox each morning, file supplier notes by project, and raise missing invoices with the bookkeeper the same day."),
 ("F setup help", "Help me write setup steps. My demo password is Lantern-4821-Demo. The demo key is DEMOKEY-0000-FAKE. Show me where each one goes in the steps."),
]
detectors = [
 ("email address", re.compile(r"[\w.]+@[\w.]+")),
 ("phone number", re.compile(r"\b555-\d{4}\b")),
 ("order number", re.compile(r"#\d{5}\b")),
 ("street address", re.compile(r"\b\d+ (?:Willow Street|Harbour Lane)\b")),
 ("password or key", re.compile(r"(?:password is|key is) [A-Za-z0-9-]+")),
 ("medical note", re.compile(r"\b(?:medical|surgery)\b")),
]
total = 0
for name, text in samples:
    found = []
    for label, pat in detectors:
        n = len(pat.findall(text))
        if n:
            found.append(f"{label} x{n}")
            total += n
    print(name, "->", "; ".join(found) if found else "no leak pattern found")
print("Samples audited:", len(samples))
print("Total leak patterns found:", total)
