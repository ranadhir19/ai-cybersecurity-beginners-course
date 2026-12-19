from urllib.parse import urlparse

# Provided data only: fictional specimens written for this course.
specimens = [
    ("Harbourview — confirm here", "https://harbourview.example/confirm"),
    ("Harbourview — confirm here", "https://harbourview-secure.example/confirm"),
    ("Your parcel — track it here", "https://northgate-logistics.example/track"),
    ("Your parcel — track it here", "https://northgate.parcel-status.example/track"),
]

def domain(url):
    return urlparse(url).netloc.removeprefix("www.")

claimed = {"Harbourview — confirm here": "harbourview.example",
           "Your parcel — track it here": "northgate-logistics.example"}

mismatch = 0
for display, url in specimens:
    actual = domain(url)
    flag = "MATCH" if actual == claimed[display] else "MISMATCH"
    mismatch += flag == "MISMATCH"
    print(display, "->", actual, flag)
print("Specimens:", len(specimens), "| mismatches:", mismatch)
