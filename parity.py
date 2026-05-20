def main():
    x = int(input("what's x? "))
    if is_even(x):
        print("the number is even")

    else:
        print("it's odd")

# def is_even(n) :
#     if n%2 == 0:
#         return True
#
#     else:
#         return False

def is_even(n):
    return n % 2 == 0

main()