import sys
from heapq import heappop, heappush


INF = 2009000999
readline = sys.stdin.buffer.readline


def dijkstra(graph, weights, start):
    n = len(graph)
    dist = [INF] * n
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        cur_dist, vertex = heappop(heap)
        if cur_dist == dist[vertex]: # актуальна ли запись из кучи
            for neighbor, weight in zip(graph[vertex], weights[vertex]):
                new_dist = cur_dist + weight
                if new_dist < dist[neighbor]: 
                    dist[neighbor] = new_dist 
                    heappush(heap, (new_dist, neighbor))
    return dist

NUM = int(readline())  # число графов

for _ in range(NUM):
    N, M = map(int, readline().split())  # количество вершин и количество ребер графа
    graph = [[] for _ in range(N)]
    weights = [[] for _ in range(N)]
    for _ in range(M):
        first, second, weight = map(int, readline().split())
        graph[first].append(second)
        graph[second].append(first)
        weights[first].append(weight)
        weights[second].append(weight)

    start = int(readline())
    dist = dijkstra(graph, weights, start)
    print(" ".join(map(str, dist)))
