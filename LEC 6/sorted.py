names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.strip())

for name in sorted(names, reverse=True): #the reverse thing is just making the sorting in ascending order not in the descending order
    print(f"hello,{name}")
