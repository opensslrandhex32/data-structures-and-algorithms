from collections import deque

N, M = map(int, input().split()) # N вершин , M рёбер
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    first, second = map(int, input().split())
    graph[first].append(second)
    graph[second].append(first)

visited = {1}
queue = deque([1])
while queue:
    vertex = queue.popleft()
    for neighbor in graph[vertex]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

print("YES" if 
      M == N - 1 and len(visited) == N 
      else "NO")
