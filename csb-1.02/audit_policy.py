import csv

rows = list(csv.DictReader(open("policy_table.csv")))

def flag(rule_id):
    return next(x for x in rows if x["rule_id"] == rule_id)

# Worst-3 tests, set by the learner from Part 2's boards: a rule is worst when
# it caps guessing cost, manufactures reuse, or leaves only a relayable proof.
checks = []
r = flag("R02")
checks.append(("R02", int(r["value"]) < 16,
               f"maximum_length={r['value']} forbids the 16-character manager style"))
r = flag("R04")
checks.append(("R04", int(r["value"]) <= 90,
               f"forced_change_days={r['value']} punishes memory, rewards reuse"))
r = flag("R07"); r8 = flag("R08")
checks.append(("R07", r["value"] == "sms_code_only" and r8["value"] == "no",
               "second_factor=sms_code_only and passkey_available=no: "
               "the only second proof can be relayed"))
for cid, hit, why in checks:
    print(cid, "FLAG" if hit else "ok", "-", why)
print("total rows audited:", len(rows))
print("flagged worst three:", [c[0] for c in checks if c[1]])
