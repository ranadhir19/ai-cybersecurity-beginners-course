# Run after the sorting listing, in the same session: ordered and
# quadrant() are reused. Every alert leaves with a first action, a
# settling fact, or a promotion condition -- never with nothing.
notes = {
    "Q01": "ACT: freeze the account's sessions and call the owner on the held number, in parallel",
    "Q09": "ACT: close the file's permission back to its named group and preserve the access log",
    "Q03": "ACT: pull the message from all 30 inboxes; ask via a channel the message did not supply whether its link was used",
    "Q02": "CHECK: settle whether the outside address is the backup provider signed last month -- one records check",
    "Q06": "CHECK: confirm the travel notice with the executive's office, on a channel the analyst chooses",
    "Q04": "CHECK: wait for a second flag or a second witness before treating one flag as a verdict",
    "Q05": "ROUTINE: confirm the scan's written schedule covers tonight, then close with that reason recorded",
    "Q08": "WATCH: promote if the disk process is still running at the next check or the owner cannot confirm the copy",
    "Q11": "WATCH: promote on any successful sign-in, or when the clerk is reached and denies the attempts",
    "Q10": "WATCH: promote if the address changes or the printer's maker cannot confirm it as an update service",
    "Q07": "BATCH: hold with Q12 as one ticket; promote if a link mismatch or a second recipient report appears",
    "Q12": "MERGED INTO Q07: a second rule's flag on the same message -- one knock, one ticket",
}
for a in ordered:
    print(a[0], "|", quadrant(a), "|", notes[a[0]])
print("annotated:", len(notes), "of", len(alerts))
