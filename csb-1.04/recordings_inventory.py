# Provided data only: a fictional person's recordings, written for this course.
recordings = [
    ("School play clip", "public", 38),
    ("Voice note in a group chat", "public", 12),
    ("Conference talk recording", "public", 240),
    ("Family dinner video", "private", 65),
    ("Voicemail greeting", "public", 9),
    ("Community radio interview", "public", 95),
]

public = [r for r in recordings if r[1] == "public"]
total_public = sum(r[2] for r in public)
working = [r for r in public if r[2] >= 10]
print("Public clips:", len(public), "| private clips:", len(recordings) - len(public))
print("Public seconds:", total_public, "| clips of at least ten seconds:", len(working))
