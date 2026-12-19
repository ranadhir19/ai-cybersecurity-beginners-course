# Provided data only: the fictional lure and footprint written for this course.
margin = {"L1": "familiarity", "L2": "authority", "L3": "familiarity",
          "L4": "urgency", "L5": "channel control"}
levers = {"authority", "urgency", "familiarity"}
print("Lines annotated:", len(margin), "| every lever used:",
      levers.issubset(set(margin.values())))

footprint = {"P1": "L2", "P2": "L1", "P3": "L3"}
print("Public lines traced:", len(footprint),
      "| lure lines fed:", sorted(footprint.values()))
