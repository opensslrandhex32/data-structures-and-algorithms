n = int(input())
matrix = []

for x in range(n):
    matrix.append(list(map(int, input().split())))

f = "YES"
for i in range(len(matrix)):
    for j in range(len(matrix)):
        if i == j and matrix[i][j] == 1 or matrix[i][j] != matrix[j][i]:
            f = "NO"
            break
print(f)