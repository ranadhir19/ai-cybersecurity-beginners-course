threats = [
    ("T1", 1, "leaked key", "server-side key in environment variables"),
    ("T2", 2, "cost runaway", "rate limit"),
    ("T3", 3, "open endpoint", "allowlist"),
    ("T4", 4, "secrets in the logs", "safe logging"),
    ("T5", 5, "late discovery", "spend alert"),
]
pins = [
    ("allowlist", 2, "the public edge", "T3"),
    ("rate limit", 3, "the counting desk inside the server", "T2"),
    ("server-side key in environment variables", 4, "the model boundary", "T1"),
    ("safe logging", 5, "where the record is written", "T4"),
    ("spend alert", 6, "the watch beneath the road", "T5"),
]
ranked = sorted(threats, key=lambda t: t[1])
print("threats ranked:", len(ranked), [t[0] for t in ranked])
print("ranks in order:", [t[1] for t in ranked])
by_id = {t[0]: t for t in threats}
for control, step, boundary, tid in pins:
    print(f"step {step}: {control} on {boundary} answers {tid} ({by_id[tid][2]})")
print("pins:", len(pins), "path steps:", [p[1] for p in pins])
print("every threat pinned exactly once:",
      sorted(p[3] for p in pins) == [t[0] for t in ranked])
print("pin control matches threat control:",
      all(by_id[p[3]][3] == p[0] or by_id[p[3]][3] in p[0] for p in pins))
