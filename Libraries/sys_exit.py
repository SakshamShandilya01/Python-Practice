# import sys
#
# if len(sys.argv) < 2:
#     sys.exit("Too few arguments")
#
# elif len(sys.argv) > 2:
#     sys.exit("Too many arguments")
#
#
# print("hello, my name is", sys.argv[1])

import sys

if len(sys.argv) < 2:
    print("Too few arguments")



for arg in sys.argv:
  print("hello, my name is", arg)