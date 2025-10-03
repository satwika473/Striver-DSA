#finding all subarrays
l = [1,2,-2,-3,4,4,-5,5,5]
n = len(l)
s=[]
for i in range(n):
    for j in range(i, n):
        subarray = l[i:j+1]
        s.append(subarray)
#print(s)
#maximum subarray sum using kadane's algorithm
max_sum = float('-inf')
current_sum = 0
for num in l:
    current_sum += num
    if current_sum > max_sum:
        max_sum = current_sum
    if current_sum < 0:
        current_sum = 0
#print("Maximum subarray sum is:", max_sum)
# has_increasing_triplet_subarray
t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    for i in range(n-2):
        if l[i]<l[i+1]<l[i+2]:
            print("YES")
            break
    else:
        print("NO")
#Subarray Sum Equals K
k=2
c=0
for i in range(n):
    for j in range(i, n):
        s= sum(l[i:j+1])
        if s==k:
           c+=1
print(c)
