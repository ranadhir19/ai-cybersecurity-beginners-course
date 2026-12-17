import secrets

# Provided excerpt of the course word list (the full repo list has 2000 words;
# this excerpt is what the filmed session loads, and the costing prints the
# list size it actually used, never an assumed one).
WORDS = ["harbour", "lantern", "meadow", "copper", "willow", "basket",
         "orbit", "velvet", "timber", "saddle", "quartz", "pencil",
         "garden", "mirror", "saffron", "tundra", "violet", "walnut",
         "zephyr", "cobalt"]
FULL_LIST = 2000

phrase = [secrets.choice(WORDS) for _ in range(5)]
print("sample phrase (from excerpt):", "-".join(phrase))
print("excerpt list size:", len(WORDS), "-> excerpt possibilities:", len(WORDS) ** 5)
print("full list costing (Part 2 board B1):", FULL_LIST ** 5)
