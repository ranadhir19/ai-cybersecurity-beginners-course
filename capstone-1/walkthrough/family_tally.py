key = {
    "S1": "attack", "S2": "attack", "S3": "attack", "S4": "attack",
    "S5": "attack", "S6": "no attack", "S7": "attack", "S8": "no attack",
    "S9": "attack", "S10": "attack", "S11": "attack", "S12": "no attack",
}
families = {
    "1.01": ["S2", "S11"],
    "1.02": ["S2", "S8", "S10"],
    "1.03": ["S1", "S5", "S6", "S7", "S12"],
    "1.04": ["S3", "S4", "S9"],
}
from collections import Counter
counts = Counter(key.values())
assert len(key) == 12 and counts["attack"] == 9 and counts["no attack"] == 3
covered = sorted({s for members in families.values() for s in members})
assert covered == sorted(key), covered
print("verdicts:", dict(counts))
print("family sizes:", {k: len(v) for k, v in families.items()})
print("all 12 specimens family-mapped:", covered == sorted(key))
