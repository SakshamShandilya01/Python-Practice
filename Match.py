# nothing it is switch with diff name
# checking the harrypotter houses by name
name = input("What's your name? ")

# match name:
#     case "Harry":
#         print("Gryffindor")
#     case "Herimone":
#         print("Gryffindor")
#     case "Ron":
#         print("Gryffindor")
#     case "Draco":
#         print("Slytherin")
#     case _:
#         print("Who?")

match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")



