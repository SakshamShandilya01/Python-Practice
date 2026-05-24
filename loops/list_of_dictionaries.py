# HOGWARTS WAY OF DOING THE CODE

students = [
    {"name": "Hermione", "house": "Gryffindor", "Patronus": "otter" },
    {"name": "Harry", "house": "Gryffindor", "Patronus": "stag"},
    {"name": "Ron", "house": "Gryffindor", "Patronus": "Jack Russel Terrier"},
    {"name":"Draco", "house":"slytherin", "Patronus": None} #in python to define a no value we should write the none except of any empty place
]

for student in students:
    print(student["name"], student["house"], student["Patronus"] , sep=",")