from collections import deque

n, m = map(int, input().split())  # кол-во стулентов и кол-во пар студентов
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    first, second = map(int, input().split())
    graph[first].append(second)
    graph[second].append(first)

colors = [-1] * (n + 1)
possible = True
for start in range(1, n + 1):
    if colors[start] != -1:
        continue

    colors[start] = 0
    queue = deque([start])
    while queue and possible:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:
            if colors[neighbor] == colors[vertex]:
                possible = False
                break
            if colors[neighbor] == -1:
                colors[neighbor] = 1 - colors[vertex]
                queue.append(neighbor)

    if not possible:
        break

if possible: 
    print("YES")
    print(*[v for v in range(1, n + 1) if colors[v] == 0])

print("YES" if possible else "NO")
