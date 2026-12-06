from math import inf


def dijkstra(graph, start, end):
    n = len(graph)
    dist = [inf] * n
    visited = set()
    dist[start] = 0

    for _ in range(n):
        min_dist, min_index = inf, -1
        for i in range(n):
            if dist[i] < min_dist and i not in visited:
                min_dist, min_index = dist[i], i

        if min_index == -1 or min_index == end:
            break

        visited.add(min_index)

        for neighbor, weight in enumerate(graph[min_index]):
            if weight >= 0:
                new_dist = weight + min_dist
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist

    return dist[end] if dist[end] != inf else -1


N, S, F = map(int, input().split())
graph = [list(map(int, input().split())) for _ in range(N)]
print(dijkstra(graph, S - 1, F - 1))
