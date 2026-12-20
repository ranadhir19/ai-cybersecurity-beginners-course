# Provided data only: the fictional flowchart and ladder written for this course.
flowchart = ["stop", "code_word", "callback", "confirm", "money_both", "do_not_act", "act"]
print("Flowchart steps:", len(flowchart), "| first step:", flowchart[0],
      "| money step:", flowchart[4])

ladder = ["sounds right", "looks right", "detector says genuine",
          "number looks familiar", "shared-history question", "code word + callback"]
print("Ladder rungs:", len(ladder), "| weakest:", ladder[0], "| strongest:", ladder[-1])

def money_may_move(code_word_ok, callback_ok):
    return code_word_ok and callback_ok

cases = [(True, True), (True, False), (False, True), (False, False)]
print("Money cases (code word, callback) -> may move:",
      [(c, money_may_move(*c)) for c in cases])
