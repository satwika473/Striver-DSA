l=list(map(int,input().split()))
#largest element in the list
max = l[0]
for i in range(0, len(l)):
    if (max < l[i]):
        max = l[i]
print(max)
#smallest element in the list
min = l[0]
for i in range(0, len(l)):
    if (min > l[i]):
        min = l[i]
print(min)
#second smallest element in the list
small = float('inf')
second_small = float('inf')
for i in range(len(l)):
    if (l[i] < small):
        second_small = small
        small = l[i]
    elif (l[i] < second_small and l[i] != small):
        second_small = l[i]
print(second_small)
#second largest element in the list
large = float('-inf')
second_large = float('-inf')
for i in range(len(l)):
    if (l[i] > large):
        second_large = large
        large = l[i]
    elif (l[i] > second_large and l[i] != large):
        second_large = l[i]
print(second_large)
#middle element in the list
l.sort()
if len(l) % 2 == 0:
    mid1 = l[len(l) // 2]
    mid2 = l[len(l) // 2 - 1]
    median = (mid1 + mid2) / 2
else:
    median = l[len(l) // 2]
print(median)
#missing elements in the list
n = len(l)
full_set = set(range(min, max + 1))
missing_elements = full_set - set(l)
print(sorted(missing_elements))
#duplicate elements in the list
duplicates = set()
seen = set()
for num in l:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)
print(sorted(duplicates))
#unique elements in the list
unique_elements = [num for num in l if l.count(num) == 1]
print(sorted(unique_elements))
#frequency of each element in the list
frequency = {} 
for num in l:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
for key, value in frequency.items():
    print(f"{key}: {value}")
#highest frequency element in the list
max_freq = max(frequency.values())
most_frequent_elements = [key for key, value in frequency.items() if value == max_freq]
print(sorted(most_frequent_elements))
#single number in the list where every other number is present twice
xorr = 0
for num in l:
    xorr ^= num
print(xorr)
#place even numbers first and odd numbers later in the list without using extra space
even_index = 0
for i in range(len(l)):
    if l[i] % 2 == 0:
        l[i], l[even_index] = l[even_index], l[i]
        even_index += 1
print(l)
#reverse the list without using extra space
start = 0
end = len(l) - 1
while start < end:
    l[start], l[end] = l[end], l[start]
    start += 1
    end -= 1
print(l)
#remove element
def removeElement(self, nums: List[int], val: int) -> int:
        m=[]
        for i in nums:
            if i!=val:
                m.append(i)
        nums[:]=m[:]
#remove duplicates
def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        i=0
        for j in range(len(nums)):
                if nums[j]!=nums[i]:
                    i+=1
                    nums[i]=nums[j]
        return i+1

def checkIfExist(self, arr: List[int]) -> bool:
        for i in range(len(arr)):
            for j in range(len(arr)):
                if i != j and arr[i] == 2 * arr[j]:
                    return True
        return False
