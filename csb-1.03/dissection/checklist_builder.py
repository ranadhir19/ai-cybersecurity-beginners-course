# The learner's recorded findings from the three passes, per specimen.
findings = {
    "Specimen 1": ["link destination disagrees with its display",
                   "header lines disagree with each other",
                   "a deadline that forbids checking"],
    "Specimen 2": ["link destination disagrees with its display"],
    "Specimen 3": ["an instruction carried by a borrowed name",
                   "a deadline that forbids checking",
                   "knowledge quoted back as if it were proof",
                   "an instrument that lives inside the message"],
}

checklist = {}
for specimen, flags in findings.items():
    for flag in flags:
        checklist.setdefault(flag, []).append(specimen)

print("MY RED-FLAG CHECKLIST — built from my own dissection")
for i, (flag, taught_by) in enumerate(checklist.items(), 1):
    print(i, flag, "| taught by:", ", ".join(taught_by))
print("Flags on my checklist:", len(checklist))
