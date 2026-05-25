# NameError -> Python does not recognize the variable/function name

try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")

print(f"x is {x}")