students = []
with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)




for student in sorted(students, key = lambda student: student["name "]):
    print(f"{student['name']} is in {student['house']}")

# A lambda function is a short, one-line anonymous function in Python.
#
# It is used when you need a small function quickly without writing def.