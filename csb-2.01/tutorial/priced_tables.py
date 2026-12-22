# Provided data only: the three fictional scenarios written for this pack (sections 3b-3d).
# Bill = delivered lures x lure price + eaten wanted x wanted price, per setting.
scenarios = {
    "A bookkeeper":  {"lure": 20,  "wanted": 80,
                      "settings": {"cautious": (2, 30), "balanced": (6, 12), "permissive": (14, 3)}},
    "B payments":    {"lure": 100, "wanted": 10,
                      "settings": {"cautious": (1, 40), "balanced": (5, 15), "permissive": (18, 4)}},
    "C club":        {"lure": 40,  "wanted": 40,
                      "settings": {"cautious": (2, 20), "balanced": (7, 7), "permissive": (16, 2)}},
}
for name, s in scenarios.items():
    bills = {k: fn * s["lure"] + fp * s["wanted"] for k, (fn, fp) in s["settings"].items()}
    best = min(bills, key=bills.get)
    print(name, bills, "-> best:", best)
