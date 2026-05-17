# ask the user for input
name = input("What's your name? ")
# if you  give too many space in the beginning of the input it will print the space too in the output so to remove that

# it removes the space from the str(string)
name = name.strip()

#it capitalises the input string but only the  first letter
#name = name.capitalize()

#it also capitalises the input but if there is some surname for rg it capitalises it's first word too
name = name.title()



#output
print(f"hello, {name}")
