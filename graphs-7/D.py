from heapq import heappop, heappush
from math import inf


def dijkstra(graph, weights, start, finish):
    dist = [inf] * len(graph)
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        cur_dist, vertex = heappop(heap)
        if vertex == finish:
            return cur_dist
        if cur_dist == dist[vertex]: # актуальна ли запись из кучи
            for neighbor, weight in zip(graph[vertex], weights[vertex]):
                new_dist = cur_dist + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    heappush(heap, (new_dist, neighbor))
    return -1


N = int(input())
price = [0] + list(map(int, input().split()))
M = int(input())
graph = [[] for _ in range(N + 1)]
weights = [[] for _ in range(N + 1)]

for _ in range(M):
    first, second = map(int, input().split())
    graph[first].append(second)
    graph[second].append(first)
    weights[first].append(price[first])
    weights[second].append(price[second])

print(dijkstra(graph, weights, 1, N))  # т.к. города нумеруются с 1
