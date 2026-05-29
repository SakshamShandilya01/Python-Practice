with open("students.csv") as file:
    for line in file:
      name, house = line.rstrip().split(",") # in python we can assign two variable for one
      print(f"{name} is in {house}")