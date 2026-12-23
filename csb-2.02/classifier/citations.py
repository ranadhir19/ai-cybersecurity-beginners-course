# Run after the classifier listing, in the same session: weights, score(),
# threshold and test are reused. One line per held-out program, naming
# every present flag and the weight it contributed.
for p in test:
    cited = [f"{f} ({weights[f]})" for i, f in enumerate(FEATURES) if p[1 + i]]
    print(p[0], "| score", score(p), "| verdict", predict(p), "| true", p[6],
          "| carried by:", ", ".join(cited) if cited else "no flags present")
