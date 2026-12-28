# Provided data only: the twelve fictional document types on
# board B2, from the same fictional desk as Part 1. Each type is
# sorted by the most sensitive material inside it, never by its
# title: the two rotas differ only in what they carry.
# Read-only counting.
items = [
    ("Published price list", "public"),
    ("Public web page text", "public"),
    ("Own marketing wording", "public"),
    ("Published job advert", "public"),
    ("Meeting agenda, topics only", "check-first"),
    ("Internal process note", "check-first"),
    ("Draft rota, names and shifts only", "check-first"),
    ("Internal project plan, no personal or secret figures", "check-first"),
    ("Customer list extract with emails", "never-paste"),
    ("Staff rota with phone numbers and medical notes", "never-paste"),
    ("Six application letters from candidates", "never-paste"),
    ("Password and key list", "never-paste"),
]

from collections import Counter
counts = Counter(tier for _, tier in items)
print("Items listed:", len(items))
print("Public:", counts["public"])
print("Check-first:", counts["check-first"])
print("Never-paste:", counts["never-paste"])
print("Never-paste items:", [name for name, tier in items if tier == "never-paste"])
