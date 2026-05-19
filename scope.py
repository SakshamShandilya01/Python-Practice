#scope is the area of a program where a variable can be accessed or used.

def main():
    name = input("What's your name? ")
    hello(name)

    def hello(to):
        print("hello" , to)

main()

# this means that they are out of the scope 