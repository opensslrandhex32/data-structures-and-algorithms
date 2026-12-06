def floyd(reachable):
    n = len(reachable)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                reachable[i][j] = reachable[i][j] or (reachable[i][k] and reachable[k][j])


N = int(input())
reachable = [list(map(int, input().split())) for _ in range(N)]
floyd(reachable)
for row in reachable:
    print(*row)
