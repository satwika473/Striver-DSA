n=5
for i in range(1,n):
    print(chr(64+i)*n)
# AAAAA
# BBBBB
# CCCCC
# DDDDD
for i in range(1,n):
    print(chr(64+i)*(i)+" "*(n-i))
# A
# BB
# CCC
# DDDD
for i in range(1,n):
    for j in range(1,n):
        print(chr(64+j),end="")
    print()
# ABCD
# ABCD
# ABCD
# ABCD
for i in range(1,n):
    for j in range(1,i+1):
        print(chr(64+j),end="")
    print()
# A
# AB
# ABC
# ABCD
for i in range(1,n):
    print(" "*(n-i)+chr(64+i)*(i))
#     A
#    BB
#   CCC 
#  DDDD
for i in range(n):
    print(" " * (n-i-1) + chr(65+i) *((2*i)+1) +" " * (n-i-1) ) 
#     A
#    BBB
#   CCCCC
#  DDDDDDD
# EEEEEEEEE


for i in range(n):
    # leading spaces
    print(" " * (n - i - 1), end="")

    # increasing letters
    for j in range(i + 1):
        print(chr(65 + j), end="")

    # decreasing letters
    for j in range(i - 1, -1, -1):
        print(chr(65 + j), end="")

    print()  # move to next line

#    A
#   ABA
#  ABCBA
# ABCDCBA

