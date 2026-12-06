import sys
from array import array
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
        if cur_dist == dist[vertex]:
            for neighbor, weight in zip(graph[vertex], weights[vertex]):
                new_dist = cur_dist + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    heappush(heap, (new_dist, neighbor))
    return -1


readline = sys.stdin.buffer.readline
N, K = map(int, readline().split())
# для каждой вершины длины дорог идут в том же порядке, что и её соседи.
graph = [[] for _ in range(N + 1)]
weights = [[] for _ in range(N + 1)]

for _ in range(K):
    first, second, length = map(int, readline().split())
    graph[first].append(second)
    graph[second].append(first)
    weights[first].append(length)
    weights[second].append(length)

start, finish = map(int, readline().split())
print(dijkstra(graph, weights, start, finish))
