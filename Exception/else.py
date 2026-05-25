# like in except we defined a certain type of error but if try runs successfully than the else runs  else

try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")
else:
    print(f"x is {x}")