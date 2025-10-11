matrix=[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
#row-wise traversal
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()  # for new line after each row
#column-wise traversal
num_rows = len(matrix)
num_cols = len(matrix[0]) if num_rows > 0 else 0
for col in range(num_cols):
    for row in range(num_rows):
        print(matrix[row][col], end=" ")
    print()  # for new line after each column
#search for an element in matrix
target = 5
found = any(target in row for row in matrix)
print("Found" if found else "Not Found")
#spiral traversal of matrix
res=[]
while matrix:
    res.extend(matrix.pop(0))
    matrix=[*zip(*matrix)][::-1]
print(res)
#generate a matrix
m=[]
for i in range(3):
    row = []
    for j in range(3):
        row.append(i * 3 + j + 1)
    m.append(row)
print(m)
n = 3
matrix1 = [[0]*n for _ in range(n)]
print(matrix1)
#transpose a matrix
def transpose(matrix):
    return [list(row) for row in zip(*matrix)]
transposed_matrix = transpose(matrix)
print(transposed_matrix)
#flip an image
def flip_and_invert_image(image):
    for row in image:
        row.reverse()
        for i in range(len(row)):
            row[i] ^= 1
    return image
class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        count = 0
        for col in zip(*strs):
            if list(col) != sorted(col):
                count += 1
        return count