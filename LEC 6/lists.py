names = []

for _ in range(3):
    names.append(input("what's your name? "))#names.append() is a Python list method used to add one item at the end of a list.

for name in sorted(names):
    print(f"hello, {name}")
