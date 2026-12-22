# Provided data only: the fictional corpus written for this course (see pack section 3a).
# A word-counting classifier: count each word's appearances per pile in training,
# then judge held-out messages by which pile's counts their words argue for.
import re, math
from collections import Counter

train = [
    ("payment failed sign in now to restore your payroll account", "spam"),
    ("urgent verify your account password expires today click here", "spam"),
    ("you won a prize claim your reward now free money", "spam"),
    ("invoice payment failed update your bank details immediately", "spam"),
    ("security alert unusual sign in verify now or account locked", "spam"),
    ("free offer claim discount now limited time winner", "spam"),
    ("your parcel held pay release fee now track here", "spam"),
    ("tax refund waiting claim your refund now provide details", "spam"),
    ("team lunch on friday please bring your own cup", "wanted"),
    ("project meeting moved to tuesday agenda attached", "wanted"),
    ("your library book is due back next week", "wanted"),
    ("invoice for last month services payment due in thirty days", "wanted"),
    ("payroll schedule for next month is now published", "wanted"),
    ("please review the draft report before friday meeting", "wanted"),
    ("supplier delivery arriving tuesday morning at warehouse", "wanted"),
    ("family dinner on sunday bring dessert if you can", "wanted"),
]
test = [
    ("urgent payment failed verify your bank account now", "spam"),
    ("claim your free prize winner reward expires today", "spam"),
    ("parcel held pay fee now to release delivery", "spam"),
    ("account locked sign in immediately to restore access", "spam"),
    ("meeting agenda for tuesday project review attached", "wanted"),
    ("your invoice payment is due in thirty days thanks", "wanted"),
    ("payroll payment failed please check the schedule", "wanted"),
    ("library book due next week please renew or return", "wanted"),
    ("please review attached invoice and update payment schedule before friday", "spam"),
    ("urgent security alert verify this sign in was you today", "wanted"),
]

def tok(s):
    return re.findall(r"[a-z]+", s.lower())

vocab, counts, totals, docs = set(), {"spam": Counter(), "wanted": Counter()}, Counter(), Counter()
for text, label in train:
    docs[label] += 1
    for w in tok(text):
        vocab.add(w); counts[label][w] += 1; totals[label] += 1
V = len(vocab)

def scores(text):
    out = {}
    for label in ("spam", "wanted"):
        s = math.log(docs[label] / sum(docs.values()))
        for w in tok(text):
            s += math.log((counts[label][w] + 1) / (totals[label] + V))
        out[label] = s
    return out

def predict(text):
    sc = scores(text)
    return "spam" if sc["spam"] > sc["wanted"] else "wanted"

train_correct = sum(1 for t, l in train if predict(t) == l)
print("train:", train_correct, "of", len(train), "(memory, not skill)")

tp = fn = fp = tn = 0
for text, label in test:
    p = predict(text)
    print(p, "| true:", label, "|", text)
    if label == "spam" and p == "spam": tp += 1
    elif label == "spam": fn += 1
    elif p == "spam": fp += 1
    else: tn += 1
print("blocked spam:", tp, "| delivered spam:", fn,
      "| blocked wanted:", fp, "| delivered wanted:", tn)
print("held-out accuracy:", (tp + tn) / len(test))
print("error bill:", fn * 50 + fp * 20, "units (50 per delivered lure, 20 per eaten wanted)")
