def main():
    student= get_student()
    # if student[0] == "padma":
    #     student[1] = "ravenclaw"
    # we can't do this because the tuple is immutable
    print(f"{student[0]} from {student[1]}")

def get_student():
    name = input("name: ")
    house = input("house: ")
    return name, house #if we put square brackets here then we can use the if statement because then it turns it in the list

if __name__ == "__main__":
  main()

# what we have done in this is tuple