from collections import deque


n, m = map(int, input().split())
graph = [[] for _ in range(n + 1)]
for _ in range(m):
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
            print(vertex, neighbor)