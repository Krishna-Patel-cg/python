list=[
    [7,8,9],
    [1,2,3],
    [4,5,6]
]

for i in range(len(list)):
    total=0
    for j in range(len(list[i])):
        total=total+list[i][j]
    print(total)