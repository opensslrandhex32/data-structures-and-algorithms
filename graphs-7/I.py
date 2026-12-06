import sys
from math import inf


def floyd(dist):
    n = len(dist)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])


readline = sys.stdin.buffer.readline
N, M = map(int, readline().split())
dist = [[inf] * N for _ in range(N)]


for vertex in range(N):
    dist[vertex][vertex] = 0

for _ in range(M):
    start, end, length = map(int, readline().split())
    start -= 1
    end -= 1
    if length < dist[start][end]:
        dist[start][end] = length
        dist[end][start] = length

floyd(dist)

res = min(range(N), key=lambda x: max(dist[x])) + 1  # НОМЕР искомого здания
# res = 0
# best_max_dist = max(dist[0])
# for vertex in range(1, N):
#     max_dist = max(dist[vertex])
#     if max_dist < best_max_dist:
#         best_max_dist = max_dist
#         res = vertex
print(res)
