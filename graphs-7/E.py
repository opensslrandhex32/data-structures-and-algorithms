import sys
from heapq import heappop, heappush
from math import inf


def earliest_arrival(graph, start, finish):
    dist = [inf] * len(graph) # earliest
    dist[start] = 0 
    heap = [(0, start)] # (времяПрибытия, деревняКуда)

    while heap:
        cur_time, village = heappop(heap)
        if cur_time == dist[village]:
            toList: list = graph[village]
            while toList and toList[-1][0] >= cur_time:
                _, to, arrivalTime = toList.pop()
                if arrivalTime < dist[to]:
                    dist[to] = arrivalTime
                    heappush(heap, (arrivalTime, to))

    return dist[finish] if dist[finish] != inf else -1


data = list(map(int, sys.stdin.buffer.read().split()))

# число деревень, номера деревень откуда и куда, кол-во рейсов
N, start, finish, R = data[:4]

graph = [[] for _ in range(N + 1)]
for i in range(4, 4 + 4 * R, 4):
    # деревня откуда, время отправления, деревня куда, время прибытия
    fr, leaveTime, to, arrivalTime = data[i:i + 4]
    graph[fr].append((leaveTime, to, arrivalTime))

for fr in graph:
    fr.sort()

print(earliest_arrival(graph, start, finish))
