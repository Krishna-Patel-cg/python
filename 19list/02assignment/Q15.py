row = int(input("Enter the number in rows"))
col = int(input("Enter the number in colm"))
matrix=[]
for i in range(row):
    list=[]
    for j in range(col):
        element=int(input(f"Enter element for {i,j}"))
        list.append(element)
    matrix.append(list)
# print(matrix,end=" ")


for i in range(row):
    for j in range(col):
       print(matrix[i][j],end=" ")
    print()