# in this we are basically going to make a function print it's square value

def main():
    x = int(input("What's the number? "))
    print("the square of the x is" , square(x))

def square(n):
# return n*n

 #OR

 return pow(n , 2)


main()