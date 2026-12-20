# The builder records only THAT a code word was agreed, never what it is:
# no secret is ever typed into this listing.
def check_protocol(setup):
    checks = [
        ("code word agreed in person", setup["code_word_in_person"]),
        ("code word never written in a message", not setup["code_word_written"]),
        ("callback number saved for every member", setup["callback_numbers"] == setup["members"]),
        ("money waits for code word AND callback", setup["money_rule_both"]),
        ("spare-key question set", setup["spare_key_set"]),
    ]
    for label, ok in checks:
        print(("PASS " if ok else "MISS ") + label)
    print("Protocol completeness:", sum(1 for _, ok in checks if ok), "of", len(checks))

draft = {"members": 4, "callback_numbers": 3, "code_word_in_person": True,
         "code_word_written": True, "money_rule_both": True, "spare_key_set": False}
print("Draft setup:")
check_protocol(draft)

completed = {"members": 4, "callback_numbers": 4, "code_word_in_person": True,
             "code_word_written": False, "money_rule_both": True, "spare_key_set": True}
print("Completed setup:")
check_protocol(completed)
