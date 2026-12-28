DEMO_KEY_BEFORE = "DEMO-KEY-0000"  # placeholder, as data only

def call_before(caller, prompt, log):
    log.append(f"startup/call: key={DEMO_KEY_BEFORE} caller={caller} prompt={prompt!r}")
    return "summary written"

log_before = []
probes_before = [("nia", "summarise my biology notes")] + [("stranger-1", "summarise this page")] + [("stranger-1", "again")] * 5
for c, p in probes_before:
    call_before(c, p, log_before)
print("BEFORE: calls accepted:", len(log_before), "of", len(probes_before))
print("BEFORE: log lines containing the key:", sum(1 for l in log_before if DEMO_KEY_BEFORE in l))
print("BEFORE: log lines storing a full prompt:", sum(1 for l in log_before if "prompt=" in l))
