from urllib.parse import urlparse

# Provided data only: fictional specimens written for this course.
links = [
    ("Specimen 1", "Harbourview — confirm here",
     "harbourview.example", "https://secure.harbourview-alerts.example/confirm"),
    ("Specimen 2", "Your parcel — track it here",
     "northgate-logistics.example",
     "https://northgate-logistics.parcel-status.example/track"),
    ("Specimen 3", "(no link — attachment and reply only)", None, None),
]

for name, display, claimed, url in links:
    if url is None:
        print(name, "| no link to inspect")
        continue
    actual = urlparse(url).netloc.removeprefix("www.")
    verdict = "MATCH" if actual == claimed else "MISMATCH"
    print(name, "| displays:", display, "| claims:", claimed,
          "| goes to:", actual, "|", verdict)
