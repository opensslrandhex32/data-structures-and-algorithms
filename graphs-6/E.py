import sys
from collections import deque

readline = sys.stdin.readline
N, M = map(int, readline().split()) # N - кол-во вершин, M - кол-во рёбер
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    first, second = map(int, readline().split())
    graph[first].append(second)
    graph[second].append(first)

visited = set()
COMPS = []
for start in range(1, N + 1):
    if start in visited:
        continue

    component = []
    queue = deque([start])
    visited.add(start)
    while queue:
        vertex = queue.popleft()
        component.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    COMPS.append(component)

print(len(COMPS))
for component in COMPS:
    print(len(component))
    print(*component)
