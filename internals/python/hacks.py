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


# Boolean short-circuit


def f():
    print("Hello")


value_1 = 3 or False  # 3
value_2 = False or 4  # 4
value_3 = 6 or f()  # Just 6 without evaluating f()
value_4 = False or f()  # Evaluate then f() and prints Hello

# Useful for setting default values since OR starts with the left first and then evaluates the right.

# Another example:
items = [1, 3, 5, 7, 9, 10]


def odd_fn(z):
    return z % 2 != 0


print(any(odd_fn(witness := item) for item in items))
# any(predicate(witness := item) for item in items)
# In case any item satisfies the predicate function, witness will hold its value!
#
#
