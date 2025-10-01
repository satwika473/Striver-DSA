l=[2,4,3,6,5,8,7,10,9]
#check if the list is sorted
is_sorted = True
for i in range(len(l) - 1):
    if l[i] > l[i + 1]:
        is_sorted = False
        break
print("Sorted" if is_sorted else "Not sorted")
#sort the list in ascending order
for i in range(len(l)):
    for j in range(i + 1, len(l)):
        if l[i] > l[j]:
            l[i], l[j] = l[j], l[i] 
print(l)
#remove duplicates from sorted list
l = list(set(l))
l.sort()
print(l)
