#rotate array by d elements
l=[1,2,3,4,5,6,7]
d=1
n=len(l)
d=d%n
rotated_array = l[d:] + l[:d]
print(rotated_array)
#check if array is rotated
if rotated_array != l:
    print("Array is rotated")
else:
    print("Array is not rotated")
