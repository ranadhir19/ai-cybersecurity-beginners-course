# Provided data only: sixteen fictional packets from the course
# firewall simulator, written for this course. Each packet carries
# three fields -- the port (the numbered door), the protocol (the
# language it speaks), and the timestamp (when it arrived). The
# engine allows three (port, protocol) pairs and blocks the rest,
# and it LOGS every decision. Nothing here touches a real network.
packets = [
    ("P01", "09:00", 443, "TCP"), ("P02", "09:00", 80, "TCP"),
    ("P03", "09:01", 53, "UDP"),  ("P04", "09:01", 22, "TCP"),
    ("P05", "09:02", 443, "TCP"), ("P06", "09:02", 3389, "TCP"),
    ("P07", "09:03", 80, "TCP"),  ("P08", "09:03", 443, "TCP"),
    ("P09", "09:04", 25, "TCP"),  ("P10", "09:04", 53, "UDP"),
    ("P11", "09:05", 443, "TCP"), ("P12", "09:05", 8080, "TCP"),
    ("P13", "09:06", 80, "TCP"),  ("P14", "09:06", 443, "UDP"),
    ("P15", "09:07", 443, "TCP"), ("P16", "09:07", 123, "UDP"),
]
ALLOWED = {(443, "TCP"), (80, "TCP"), (53, "UDP")}

def decide(port, protocol):
    return "ALLOW" if (port, protocol) in ALLOWED else "BLOCK"

log = []
for pid, ts, port, proto in packets:
    d = decide(port, proto)
    log.append((pid, ts, port, proto, d))
    print(pid, ts, "port", port, proto, "->", d)
print("Logged decisions:", len(log))
print("Allowed:", sum(1 for row in log if row[4] == "ALLOW"))
print("Blocked:", sum(1 for row in log if row[4] == "BLOCK"))
