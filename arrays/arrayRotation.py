l=[1,2,3,4,5,6,7]
#left rotation
#consider left rotation by n places means to pop elements from front and append them to end
n=1
for i in range(n):
    temp=l.pop(0)
    l.append(temp)
print(l)
#right rotation
#consider right rotation by n places means to pop elements from end and insert them at front
for i in range(n):
    temp=l.pop()
    l.insert(0,temp)
print(l)
#optimized approach pythonic way
l=l[n:]+l[:n] #left rotation
l=l[-n:]+l[:-n] #right rotation
#Check if one array is a rotation of another
a=[1,2,3,4,5]
b=[3,4,5,1,2]   
if len(a)!=len(b):
    print("No")
else:
    temp=a+a
    if b in temp:
        print("Yes")
    else:
        print("No")
#1234512345
#Find how many times an array has been rotated (rotation count)
#array is given in sorted order and then rotated
a=[15,18,2,3,6,12]
min_val=min(a)  
index=a.index(min_val)
print(index) #number of times array has been rotated
#optimized approach using linear search
l = [15, 18, 2, 3, 6, 12]
n = len(l)
for i in range(n):
        if l[i] > l[(i + 1) % n]:
            print((i + 1) % n)
        print(0)
#Find sum of all rotations of array
l = [1, 2, 3]
n = len(l)
total_sum = sum(l)
rotation_sum = 0
for i in range(n):
    rotation_sum += i * l[i]
result = rotation_sum
for i in range(1, n):
    rotation_sum = rotation_sum + total_sum - n * l[n - i]
    result += rotation_sum
print(result)
l = [1, 2, 3]
# Rotations:
# [1, 2, 3] → 0*1 + 1*2 + 2*3 = 0 + 2 + 6 = 8
# [3, 1, 2] → 0*3 + 1*1 + 2*2 = 0 + 1 + 4 = 5
# [2, 3, 1] → 0*2 + 1*3 + 2*1 = 0 + 3 + 2 = 5

# Sum of all rotations = 8 + 5 + 5 = 18

#Maximum sum of i*arr[i] among all rotations of a given array
l = [8, 3, 1, 2]
n = len(l)
total_sum = sum(l)
rotation_sum = 0
for i in range(n):
    rotation_sum += i * l[i]
max_sum = rotation_sum
for i in range(1, n):
    rotation_sum = rotation_sum + total_sum - n * l[n - i]
    if rotation_sum > max_sum:
        max_sum = rotation_sum
print(max_sum)