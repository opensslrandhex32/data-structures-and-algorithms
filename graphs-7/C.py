from math import inf

def dijkstra(graph, start, finish):
    n = len(graph)
    dist = [inf] * n
    prev = [-1]  * n 
    dist[start] = 0
    visited = set() 
    for _ in range(n): 
        min_dist, min_index = inf, -1
        for i in range(n): 
            if dist[i] < min_dist and i not in visited:
                min_dist, min_index = dist[i], i 

        if min_index == -1 or min_index == finish: 
            break 

        visited.add(min_index) 
        for i in range(n):
            for neighbor, weight in enumerate(graph[min_index]): 
                if weight >= 0: 
                    new_dist = min_dist + weight 
                    if new_dist < dist[neighbor]: 
                        dist[neighbor] = new_dist 
                        prev[neighbor] = min_index
    return dist, prev


N, S, F = map(int, input().split())
start, finish = S - 1, F - 1
graph = [list(map(int, input().split())) for _ in range(N)]
dist, prev = dijkstra(graph, start, finish)


if dist[finish] == inf:
    print(-1)
else:
    path = []
    vertex = finish
    while vertex != -1:
        path.append(vertex + 1)
        vertex = prev[vertex]

    print(*reversed(path))
