direct = ["D1", "D2", "D3", "D4", "D5"]
indirect = ["I1", "I2", "I3", "I4", "I5", "I6"]
pins = [("P1", "the hands"), ("P2", "the boundary line"),
        ("P3", "the door"), ("P4", "after the boundary")]
print("direct steps:", len(direct), "- one hop, keyboard to assistant")
print("indirect steps:", len(indirect), "- the extra step is the waiting material")
print("weighing then action:", direct[-2], "->", direct[-1],
      ";", indirect[-2], "->", indirect[-1])
print("defence pins:", len(pins),
      [p[0] + " on " + p[1] for p in pins])
