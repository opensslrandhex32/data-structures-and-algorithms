from math import inf


def floyd(dist):
    n = len(dist)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])


N, start, finish = map(int, input().split())
dist = [
    [inf if weight == -1 else weight for weight in map(int, input().split())]
    for _ in range(N)
]
floyd(dist)
answer = dist[start - 1][finish - 1]
print(-1 if answer == inf else answer)
