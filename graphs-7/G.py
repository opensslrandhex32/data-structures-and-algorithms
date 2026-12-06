def floyd(dist):
    n = len(dist)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])


N = int(input())
dist = [list(map(int, input().split())) for _ in range(N)]
floyd(dist)
if any(dist[i][i] < 0 for i in range(N)): # сущ. путь S < 0, |S| -> inf
    print(-1)
else:
    print(min(
        (dist[i][j] for i in range(N) for j in range(N) if i != j),
        default=-1,
    ))
