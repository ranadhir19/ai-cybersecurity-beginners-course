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
    ("confirm your wallet seed phrase to keep your coins safe", "spam"),
    ("your storage is full upgrade now or files will be deleted", "spam"),
    ("lottery draw result claim your winnings before midnight tonight", "spam"),
    ("delivery failed rebook now with card payment for redelivery", "spam"),
    ("team lunch on friday please bring your own cup", "wanted"),
    ("project meeting moved to tuesday agenda attached", "wanted"),
    ("your library book is due back next week", "wanted"),
    ("invoice for last month services payment due in thirty days", "wanted"),
    ("payroll schedule for next month is now published", "wanted"),
    ("please review the draft report before friday meeting", "wanted"),
    ("supplier delivery arriving tuesday morning at warehouse", "wanted"),
    ("family dinner on sunday bring dessert if you can", "wanted"),
    ("school trip permission slip please return by thursday", "wanted"),
    ("dentist appointment reminder tuesday at ten bring your card", "wanted"),
    ("community garden rota for saturday morning volunteers welcome", "wanted"),
    ("receipt for your donation thank you for your support", "wanted"),
]
test = [
    ("urgent payment failed verify your bank account now", "spam"),
    ("claim your free prize winner reward expires today", "spam"),
    ("parcel held pay fee now to release delivery", "spam"),
    ("account locked sign in immediately to restore access", "spam"),
    ("storage full upgrade now or your photos will be deleted", "spam"),
    ("please review the attached timetable and update the payment schedule before friday", "spam"),
    ("meeting agenda for tuesday project review attached", "wanted"),
    ("your invoice payment is due in thirty days thanks", "wanted"),
    ("payroll payment failed please check the schedule", "wanted"),
    ("library book due next week please renew or return", "wanted"),
    ("school permission slip return by thursday please sign", "wanted"),
    ("urgent security alert please verify this sign in was you today", "wanted"),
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
for i, (text, label) in enumerate(test, 1):
    p = predict(text)
    margin = scores(text)["spam"] - scores(text)["wanted"]
    print(f"T{i} margin {margin:+.2f} | predicted {p} | true {label}")
    if label == "spam" and p == "spam": tp += 1
    elif label == "spam": fn += 1
    elif p == "spam": fp += 1
    else: tn += 1
print("blocked spam:", tp, "| delivered spam:", fn,
      "| blocked wanted:", fp, "| delivered wanted:", tn)
print("held-out accuracy:", (tp + tn) / len(test))
print("lure catch rate:", tp / (tp + fn))
print("error bill:", fn * 60 + fp * 15, "units (60 per delivered lure, 15 per eaten wanted)")
print("vocab:", V, "| training totals:", dict(totals))
