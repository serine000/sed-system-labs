from pathlib import PurePath

# zip
first = ["Anna", "Bob", "Carole"]
last = ["Smith", "Johnson", "Williams"]
age = [12, 14, 19]

names = dict(zip(first, last))

# path matching
print(names)
print(PurePath("a/b.py").match("*.py"))

# enumerate

for index, name in enumerate(first, start=-9):
    print(f"At index {index}, name {name}")


starts = [1, 10, 21, 30]
stops = [9, 15, 28, 52]
dict(enumerate(zip(starts, stops)))
