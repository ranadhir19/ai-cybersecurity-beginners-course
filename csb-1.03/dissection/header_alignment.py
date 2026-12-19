# Provided data only: the header lines of the fictional specimens in 3a.
headers = [
    ("Specimen 1", "harbourview.example",
     "harbourview-alerts.example", "harbourview-alerts.example"),
    ("Specimen 2", "northgate-logistics.example",
     "northgate-logistics.example", "northgate-logistics.example"),
    ("Specimen 3", "northgate-logistics.example",
     "northgate-logistics.example", "northgate-logistics.example"),
]

for name, frm, reply, ret in headers:
    agree = frm == reply == ret
    print(name, "| From:", frm, "| Reply-To:", reply,
          "| Return-Path:", ret, "|", "AGREE" if agree else "DISAGREE")
