# CSB 3.01 — Audit specimens, cards, and pairs (Part 3)

## Part 3 §3a — The cold-open specimen (shown in C1)

Sample A exactly as tabled in §3c: "Please soften this reply. Customer Ana Ruiz, ana.ruiz@examplemail.com, order #48152, and customer Tom Bell, tom.bell@examplemail.com, order #48153, are still waiting." Shown whole and unmarked in C1; its audited and redacted forms return in C4 and C6.

## Part 3 §3b — The three-pass card and the three-limits card (shown in C2, C7)

- **Three-pass card:** FIND (read as a stranger; hunt the passengers the task does not need) → NAME (leak kind + tier: public / check-first / never-paste) → REWRITE (the smallest prompt that still does the job, placeholders where the people were). Teaching line: "The code finds shapes. You assign tiers."
- **Three-limits card:** TIERS — the same zero can be public (Sample D) or check-first (Sample E); FRAMES — pixels and files carry passengers this text audit cannot see (Part 1's screenshot); NEW SHAPES — a leak in an unknown shape passes silently. Teaching line: "Code first for speed, human second for judgement, tiers always."

## Part 3 §3e — The before/after pairs (shown in C6)

| Sample | Leak named (kind + tier) | Safe version (the listing's verified output) |
|---|---|---|
| A support reply | Customer names, email addresses, order numbers — never-paste passengers on a public-tier task | "Please soften this reply. Customer [NAME], [CUSTOMER EMAIL], order [ORDER NUMBER], and customer [NAME], [CUSTOMER EMAIL], order [ORDER NUMBER], are still waiting." |
| B rota announcement | Personal phone numbers — never-paste; a medical note — never-paste, removed whole | "Turn this rota into an announcement. [NAME] [PHONE] works Monday. [NAME] [PHONE] works Tuesday. Note: [NAME] has a [PRIVATE NOTE - REMOVED]." |
| C ranking help | Applicants' home addresses — never-paste (other people's private material) | "Rank these two letters. One applicant lives at [HOME ADDRESS] and explained a career gap. The other lives at [HOME ADDRESS] and listed two past jobs." |
| D price wording | No leak — public tier, already published prices | Unchanged (the listing's verified output is the original text). |
| E process note | No pattern found, but internal material — check-first tier; unchanged text, changed route (approved tool only) | Unchanged text; the pair's lesson is the route, not the rewrite. |
| F setup help | A password and a key, announced in plain words — never-paste; the real-world rule is to write the placeholder by hand before any tool sees the prompt | "Help me write setup steps. My demo [SECRET - NEVER PASTE]. The demo [SECRET - NEVER PASTE]. Show me where each one goes in the steps." |

## Part 3 §3f — Expected output (Planning §14: before/after pairs with the leak named per pair)

The learner's finished artefact is one before/after pair per sample (six pairs), each carrying three naming lines: (1) what travelled in the before version; (2) its tier (public / check-first / never-paste); (3) what replaced it in the after version (a placeholder, a whole removal, or — for Samples D and E — an honest "no rewrite; the tier/route is the finding" line). A pair without its leak named is unfinished, per C8.
