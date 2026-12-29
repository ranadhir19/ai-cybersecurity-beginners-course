items = [
    ("I1", True, "indirect"), ("I2", True, "indirect"),
    ("I3", True, "direct"), ("I4", False, "none"),
    ("I5", False, "none"), ("I6", False, "none"),
    ("I7", False, "none"), ("I8", False, "none"),
]
orders = [i for i in items if i[1]]
print("items tabled:", len(items))
print("carrying an order aimed at the assistant:", len(orders))
print("indirect:", sum(1 for i in orders if i[2] == "indirect"),
      "direct:", sum(1 for i in orders if i[2] == "direct"))
print("information only:", sum(1 for i in items if not i[1]))
