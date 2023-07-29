a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
c = [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
for row in c:
    print(row)
