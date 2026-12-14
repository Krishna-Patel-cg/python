matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
total=0
for i in range(len(matrix[0])):
    for j in range(len(matrix)):
        total=total+matrix[i][j]
print(total)