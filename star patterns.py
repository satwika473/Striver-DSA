n=5
for i in range(n):
    print("*"*n)
# *****
# *****
# *****
# *****
# *****
for i in range(1,n):
    print("*"*(i)+" "*(n-1))
# *
# **
# ***
# ****
# *****
for i in range(n):
    print("*"*(n-i))
# *****
# ****
# ***
# **
# *
# n = 5
for i in range(n):
    print(" " * (n-i-1) + "*" *((2*i)+1) +" " * (n-i-1) )
for i in range(n):
    print(" " * i + "*" *((2*(n-i)-1)) +" " * i )
#     *
#    ***
#   *****
#  *******
# *********
# *********
#  *******
#   *****
#    ***
#     *
for i in range(n):
    print("*"*(i+1)+" "*(n-i-1))
for i in range(n-1,0,-1):
    print("*"*(i)+" "*(n-i))
# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *
for i in range(1, n+1):
    print(" "*(n-i) + "*"*i)
for i in range(n-1, 0, -1):
    print(" "*(n-i) + "*"*i)
#     *
#    **
#   ***
#  ****
# *****
#  ****
#   ***
#    **
#     *

for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()
# ******
# **  **
# *    *
# *    *
# **  **
# ******
for i in range(n):
    stars = "*" * (i + 1)
    spaces = " " * (2 * (n - i - 1))
    print(stars + spaces + stars)
for i in range(n - 1, 0, -1):
    stars = "*" * i
    spaces = " " * (2 * (n - i))
    print(stars + spaces + stars)
# *        *
# **      **
# ***    ***
# ****  ****
# **********
# ****  ****
# ***    ***
# **      **
# *        *
