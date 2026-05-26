def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
 while True:
    try:
        return int(input("What's x? "))

    except ValueError:
        pass # I’ll write this part later that's what pass mean it helps to run a block if it's empty by not writing anything in it



main()