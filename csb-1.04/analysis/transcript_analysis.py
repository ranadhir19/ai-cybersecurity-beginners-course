# Provided data only: six fictional clips written for this course.
# "truth" is the lab's own label, supplied so learners can check their
# analysis; real messages never arrive with a label attached.
clips = [
    ("Clip A", "real", 11,
     "Mum it is me I am at the station [pause] my train gets in at six forty [pause] can you meet me by the side gate please"),
    ("Clip B", "synthetic", 11,
     "Mum it is me I am at the station my train gets in at six forty can you meet me by the side gate please bring the spare keys"),
    ("Clip C", "real", 9,
     "Hi love the car has failed its test [pause] nothing dangerous just the brakes [pause] they can fix it Thursday [pause] I will get the bus home tonight"),
    ("Clip D", "synthetic", 10,
     "Hello this is your manager speaking the payment details for the supplier have changed please use the new account today and confirm when it is done"),
    ("Clip E", "real", 10,
     "Gran says thank you for the flowers [pause] she laughed at the card [pause] call her Sunday she will be home all day"),
    ("Clip F", "synthetic", 11,
     "Grandma it is me I lost my phone at practice this is my friend number please send the money for a new one today do not tell Mum yet"),
]

for name, truth, seconds, text in clips:
    tokens = text.split()
    pauses = tokens.count("[pause]")
    words = len([t for t in tokens if t != "[pause]"])
    print(name + ":", truth, "| words", words, "| duration", str(seconds) + "s",
          "| pace", round(words / seconds * 60, 1), "wpm | pauses", pauses)

for label in ("real", "synthetic"):
    group = [c for c in clips if c[1] == label]
    paces, total_pauses = [], 0
    for name, truth, seconds, text in group:
        tokens = text.split()
        total_pauses += tokens.count("[pause]")
        words = len([t for t in tokens if t != "[pause]"])
        paces.append(words / seconds * 60)
    print(label + ": clips", len(group), "| total pauses", total_pauses,
          "| pace spread", round(max(paces) - min(paces), 1), "wpm")
