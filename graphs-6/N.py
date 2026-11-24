from collections import deque


n = int(input())
graph = [[] for _ in range(n + 1)]
for v in range(1, n + 1):
    key_box = int(input())
    graph[v].append(key_box)
    graph[key_box].append(v)

visited = set()
count = 0
for start in range(1, n + 1):
    if start in visited:
        continue

    count += 1
    queue = deque([start])
    visited.add(start)
    while queue:
        v = queue.popleft()
        for neighbor in graph[v]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

print(count)
