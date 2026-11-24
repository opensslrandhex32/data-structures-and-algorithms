import sys
from collections import deque


def shortest_path(N, startXY, finishXY):
    moves = (
        (-1, -2), (-1, 2), (2, -1), (2, 1),
        (-2, -1), (-2, 1), (1, -2), (1, 2),
    )
    prev = {startXY: None}
    queue = deque([startXY])
    while queue and finishXY not in prev:
        x1, y1 = queue.popleft()
        for dx, dy in moves:
            x2, y2 = x1 + dx, y1 + dy
            cell = (x2, y2)
            if (
                1 <= x2 <= N and
                1 <= y2 <= N and
                cell not in prev
            ):
                prev[cell] = (x1, y1)
                queue.append(cell)

    path = []
    cell = finishXY
    while cell:
        path.append(cell)
        cell = prev[cell]
    path.reverse()
    return path


N, x1, y1, x2, y2 = map(int, sys.stdin.buffer.read().split())

path = shortest_path(N, (x1, y1), (x2, y2))
print(len(path) - 1)
for cell in path:
    print(*cell)
