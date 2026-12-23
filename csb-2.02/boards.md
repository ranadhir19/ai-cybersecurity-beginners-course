# CSB 2.02 Part 2 — Boards B1–B3 (repo-bound)

## Board B1 — The family table

The same table is provided as data in `family-table.csv`.

| Family | Does | Spreads by | Wants |
|---|---|---|---|
| Virus | Attaches itself to a clean file | Travels when the file is shared | A carrier, opened |
| Worm | Copies itself | Machine to machine, no click | The network itself |
| Trojan | Dresses as something wanted | A person installs it | To be welcomed in |
| Spyware / keylogger | Watches and records | Quietly, inside other arrivals | What you type |
| RAT (remote access trojan) | Hands the machine over | Like the trojan it is named for | Control itself |
| Ransomware | Copies, then locks | Through the ordinary lure | Your files, held hostage |

Teaching line printed under the table: "The name matters less than the movement." (Part 1 §3b, carried verbatim so the two parts read as one topic.)

## Board B2 — The ransomware timeline and its three rings

- **Beats (v1 and v2, left to right):** (1) the lure arrives, researched, naming a real supplier; (2) the first click; (3) copies of valuable files sent away, quietly; (4) the originals locked, file after file; (5) the ransom note with two threats (files stay locked / copies published) — double extortion, its order being the trick.
- **Rings (v2 only, drawn complete before W5):** Ring 1 on beat 1 — verification on a channel the learner chose (Module 1's habit); Ring 2 between beats 3 and 4 — a behaviour watch raising the alarm on rapid file changes plus an unknown address; Ring 3 after beat 5 — separate, practised backups, built before the attack, restoring the work and refusing the first threat.
- Teaching line printed under the timeline: "A defence has to win at only one moment." (Part 1 §3b, carried verbatim.)

## Board B3 — One file, two views

- **Signature view (left frame), the invoice helper:** name plausible; size unremarkable; fingerprint — no match on the known-bad list; icon and description as expected. Foot line: "All this frame can honestly say: nobody has caught and published this file before."
- **Behaviour view (right frame), the same file:** rapid file changes — yes; contacts an unknown address — yes; watches keystrokes — no; copies itself — no; hides from the process list — no. Foot line: "Two flags together. In Part 1's counting, two or more flags was the malicious pattern; exactly one was benign."

`two_views.py` (Part 2 §3e) reproduces both views for the invoice helper (2 flags, two-or-more pattern, malicious) and the backup tool (1 flag, one-flag-or-fewer pattern, benign).
