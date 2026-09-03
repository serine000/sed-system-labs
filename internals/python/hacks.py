from pathlib import PurePath

first = ["Anna", "Bob", "Carole"]
last = ["Smith", "Johnson", "Williams"]
age = [12, 14, 19]

names = dict(zip(first, last))

print(names)
print(PurePath("a/b.py").match("*.py"))
