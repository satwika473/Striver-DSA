n=5
for i in range(1,n):
    print(str(i)*n)
# 11111
# 22222
# 33333
# 44444
for i in range(1,n):
    print(str(i)*(i)+" "*(n-1))
# 1
# 22
# 333
# 4444
for i in range(1,n):
    for j in range(1,n):
        print(j,end="")
    print()
# 1234
# 1234
# 1234
# 1234
for i in range(1,n):
    for j in range(1,i+1):
        print(j,end="")
    print()
# 1
# 12
# 123
# 1234
for i in range(1,n):
    print(" "*(n-i)+str(i)*(i))
#     1
#    22
#   333
#  4444
