purchases = [
    ("food", 12.5),
    ("books", 30.0),
    ("food", 7.5),
    ("games", 20.0),
    ("books", 15.0)
]

def total_by_category(purchases):
    """ Return a dictionary mapping each category to the total amount spent in that category."""
    totals = {}
    for category, amount in purchases:
        totals[category] = totals.get(category, 0) + amount
    return totals
print(total_by_category(purchases))


cs = ["alice", "bob", "carol", "dave"]
math = ["carol", "eve", "alice", "frank"]

def compare_rosters(cs, math):
    """Return a dictionary with three keys:"""
    return {
        "both:": sorted(list(set(cs) & set(math))),
        "either": sorted(list(set(cs) | set(math))),
        "exactly_one": sorted(list(set(cs) ^ set(math)))
    }
print(compare_rosters(cs, math))



import re

text = """
Project due 2026-12-10. Exam on 2026-12-15, grades posted by 2026-12-20. Meet in room 2026-A at 12-30.
"""

def find_dates(text):
    return re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)


find_dates("no dates here")
# []

re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)
