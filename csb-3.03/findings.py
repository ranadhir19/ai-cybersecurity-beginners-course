findings = [
    ("F1", "API key sitting in visitor (client) code", "critical", "server-side key in environment variables"),
    ("F2", "API key committed to a public repository", "critical", "revoke and rotate; key in environment variables"),
    ("F3", "No rate limit on calls per caller", "high", "rate limit"),
    ("F4", "No spend alert set", "high", "spend alert"),
    ("F5", "Endpoint open to any caller (no allowlist)", "high", "allowlist"),
    ("F6", "Startup log prints the key", "medium", "safe logging: redact secrets"),
    ("F7", "Full user prompts stored in logs by default", "medium", "safe logging: log metadata only"),
    ("F8", "No plan to rotate the key after a leak", "low", "rotation plan"),
]
from collections import Counter
counts = Counter(sev for _, _, sev, _ in findings)
print("findings tabled:", len(findings))
print("critical:", counts["critical"], "high:", counts["high"],
      "medium:", counts["medium"], "low:", counts["low"])
print("in the logs:", sum(1 for f in findings if "log" in f[1].lower() or "prompts stored" in f[1]))
print("critical findings:", [f[0] for f in findings if f[2] == "critical"])
