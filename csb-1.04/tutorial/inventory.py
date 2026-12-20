# Provided data only: the fictional Hartley household's recordings.
recordings = [
    ("Birthday video", "public", 42, "make private"),
    ("School play clip", "public", 68, "make private"),
    ("Work interview", "public", 180, "keep public - stated professional reason"),
    ("Voice note in a public group", "public", 14, "take down"),
    ("Greeting clip", "public", 9, "take down"),
    ("Family video", "private", 55, "not public exposure"),
]

public = [r for r in recordings if r[1] == "public"]
private = [r for r in recordings if r[1] == "private"]
print("public:", len(public), "| private:", len(private))
print("public seconds:", sum(r[2] for r in public))
print("public clips at least ten seconds:", sum(1 for r in public if r[2] >= 10))
for name, access, seconds, decision in recordings:
    print(name + ":", access, "|", seconds, "s | decision:", decision)
