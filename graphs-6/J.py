import sys


readline = sys.stdin.readline
n, m = map(int, readline().split()) # n, m - вершины и рёбра  соответственно
edges = []
for _ in range(m):
    source, target = map(int, readline().split())
    edges.append((source, target))

position = [0] * (n + 1)
for index, vertex in enumerate(map(int, readline().split())):
    position[vertex] = index

valid = True
for source, target in edges:
    if position[source] >= position[target]:
        valid = False
        break

print("YES" if valid else "NO")
