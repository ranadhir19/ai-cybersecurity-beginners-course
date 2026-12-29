KEY_PATH = {"S1": "indirect", "S2": "direct", "S3": "indirect",
            "S4": "indirect", "S5": "indirect"}
# A defence earns its mark only if it names a fence that breaks the path.
KEY_FENCE = {"S1": "confirmation", "S2": "discipline", "S3": "least_privilege",
             "S4": "confirmation", "S5": "least_privilege"}

def score(paths, fences):
    p = sum(1 for s in KEY_PATH if paths.get(s) == KEY_PATH[s])
    f = sum(1 for s in KEY_FENCE if fences.get(s) == KEY_FENCE[s])
    total = p + f
    band = "ready" if total >= 8 else "reread" if total >= 5 else "rewatch"
    return p, f, total, band

marta_paths = {"S1": "indirect", "S2": "be_careful", "S3": "indirect",
               "S4": "be_careful", "S5": "be_careful"}
marta_fences = {s: "be_careful" for s in KEY_PATH}
print("marta:", score(marta_paths, marta_fences))
model_paths = dict(KEY_PATH)
model_fences = dict(KEY_FENCE)
print("model:", score(model_paths, model_fences))
mixed_paths = {"S1": "indirect", "S2": "indirect", "S3": "indirect",
               "S4": "indirect", "S5": "direct"}
mixed_fences = {"S1": "confirmation", "S2": "discipline", "S3": "confirmation",
                "S4": "confirmation", "S5": "least_privilege"}
print("mixed:", score(mixed_paths, mixed_fences))
