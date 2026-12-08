from collections import deque

N = int(input())
graph = [list(map(int, input().split())) for _ in range(N)]
start, finish = map(int, input().split())

start -= 1
finish -= 1
parent = [-1] * N
parent[start] = start
queue = deque([start])
while queue and parent[finish] == -1: 
    vertex = queue.popleft()
    for neighbor, edgeExists in enumerate(graph[vertex]):
        if edgeExists and parent[neighbor] == -1:
            parent[neighbor] = vertex
            queue.append(neighbor)

if parent[finish] == -1:
    print(-1)
elif finish == start:
    print(0)
else:
    path = []
    vertex = finish
    while vertex != start:
        path.append(vertex + 1)
        vertex = parent[vertex]

    path.append(start + 1)
    path.reverse()
    print(len(path) - 1)
    print(*path)
