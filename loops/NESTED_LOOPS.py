# DOING IT IN THE MARIO WAY

# def main():
#     print_square(3)
#
# def print_square(size):
#
#     for i in range(size):
#         for j in range(size):
#             print("#",end="")
#         print()
#
# main()

#THIS WAS THE FIRST WAY TO DO IT NOW 2ND WAY IS

# def main():
#     print_square(3)
#
# def print_square(size):
#     for i in range(size):
#         print("#"*size)
#
#
# main()

#Another way to write this code so it is understandable

def main():
    print_square(3)

def print_square(size):
    for i in range(size):
        print_row(size)


def print_row(width):
    print("#"*width)

main()