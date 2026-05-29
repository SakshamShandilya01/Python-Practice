# x = int(input("What's x? "))
# y = int(input("What's y? "))
# z = x+y
# print(z)

# 2nd way to write it is, and it's the most convenience way

# x = int(input("What's x? "))
# y = int(input('Whats y? '))
#  print(x+y)

# 3rd way to shorten the code but not recommended for the often use

# print(int(input("What's x? ")) +int(input('Whats y? ')))



# now gonna work with a floating type

# x = float(input("What's x? "))
# y = float(input("What's y? "))
# z = round(x+y) # this round feature just round off the number to the nearest integer
# print(f"{z:,}")

#DIVISION with float


# x = float(input("What's x? "))
# y = float(input("What's y? "))
# z = round(x/y,2)
# print(z)

#OR we can do is

# x = float(input("What's x? "))
# y = float(input("What's y? "))
# z = (x/y)
# print(f"{z: .2f}") #.2f tells that it will get roundoff till the 2nd decimal value


## Just making it for using in the other code

def square(n):
    return n*n
