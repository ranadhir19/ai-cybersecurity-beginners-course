# Provided data only: ten fictional messages written for this course.
# Features: link_lies (destination differs from display text),
# urgent_words (count), sender_authorised (server may speak for the
# address), label (the true answer, supplied for this lesson only).
messages = [
    ("Payroll warning",      True,  3, False, "spam"),
    ("Parcel redelivery",    True,  2, False, "spam"),
    ("Supplier invoice",     False, 0, True,  "wanted"),
    ("Password reset",       True,  4, False, "spam"),
    ("Meeting notes",        False, 0, True,  "wanted"),
    ("Charity appeal",       False, 1, False, "spam"),
    ("Statement notice",     False, 0, True,  "wanted"),
    ("Supplier reminder",    False, 1, False, "wanted"),
    ("Prize notice",         True,  3, False, "spam"),
    ("Team newsletter",      False, 0, True,  "wanted"),
]

spam = [m for m in messages if m[4] == "spam"]
wanted = [m for m in messages if m[4] == "wanted"]
lying = [m for m in messages if m[1]]
print("Spam:", len(spam), "| wanted:", len(wanted))
print("Link lies:", len(lying), "| all spam:", all(m[4] == "spam" for m in lying))
print("Wanted but sender not authorised:", sum(1 for m in wanted if not m[3]))
