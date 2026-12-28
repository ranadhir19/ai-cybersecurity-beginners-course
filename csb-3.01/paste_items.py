# Provided data only: nine fictional items from one fictional desk,
# each already sorted by the lesson's three tiers. Read-only counting.
# The tier follows the material inside the item, never its title:
# the two rotas differ only in what they carry.
items = [
    ("Published price list", "public"),
    ("Customer list extract with emails", "never-paste"),
    ("Draft rota, names and shifts only", "check-first"),
    ("Public web page text", "public"),
    ("Staff rota with phone numbers and medical notes", "never-paste"),
    ("Internal process note", "check-first"),
    ("Own marketing wording", "public"),
    ("Six application letters from candidates", "never-paste"),
    ("Meeting agenda, topics only", "check-first"),
]

from collections import Counter
counts = Counter(tier for _, tier in items)
print("Items listed:", len(items))
print("Public:", counts["public"])
print("Check-first:", counts["check-first"])
print("Never-paste:", counts["never-paste"])
print("Never-paste items:", [name for name, tier in items if tier == "never-paste"])
