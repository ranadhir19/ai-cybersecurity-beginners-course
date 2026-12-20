# Provided data only: the fictional provenance fields carried by the clips in 3b.
FIELDS = ["device", "created", "original_filename", "edit_history"]
metadata = [
    ("Clip A", "real",      ["device", "created", "original_filename", "edit_history"]),
    ("Clip B", "synthetic", ["created"]),
    ("Clip C", "real",      ["device", "created", "original_filename"]),
    ("Clip D", "synthetic", ["created", "original_filename"]),
    ("Clip E", "real",      ["device", "created", "original_filename", "edit_history"]),
    ("Clip F", "synthetic", []),
]

for name, truth, present in metadata:
    missing = [f for f in FIELDS if f not in present]
    print(name + ":", truth, "| provenance", len(present), "of", len(FIELDS),
          "| missing:", ", ".join(missing) if missing else "none")

for label in ("real", "synthetic"):
    group = [m for m in metadata if m[1] == label]
    total = sum(len(m[2]) for m in group)
    print(label + ": provenance fields present", total, "of", len(group) * len(FIELDS))
