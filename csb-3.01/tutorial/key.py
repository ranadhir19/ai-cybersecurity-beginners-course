# Provided data only: the model rules of section 3c, written for
# this course, counted mechanically. The three lists, their
# checker, and the route are the exercise's standard.
model = {
    "never-paste": [
        "Customer list extract with email addresses",
        "Staff rota with phone numbers and medical notes",
        "Six application letters from candidates",
        "Password and key list",
        "Unreleased price draft",
        "Screenshot carrying a customer list at its edge",
    ],
    "check-first": [
        "Meeting agenda, topics only",
        "Internal process note",
        "Draft rota, names and shifts only",
        "Internal project plan, no personal or secret figures",
    ],
    "free": [
        "Published price list",
        "Public web page text",
        "Own marketing wording",
        "Published job advert",
    ],
}
checker = "Helen Ward, office manager, same working day"
route_cases = ["approved tool cannot hold the work",
               "unapproved tool already used"]
for name, entries in model.items():
    print(name, "entries:", len(entries))
print("Total entries:", sum(len(v) for v in model.values()))
print("Named checker:", checker)
print("Route cases covered:", len(route_cases))
print("Marks available: 4 concrete + 3 checker + 3 route = 10")
