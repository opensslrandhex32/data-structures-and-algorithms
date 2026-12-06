from collections import deque


ROWS, COLS = map(int, input().split())
maze = [list(map(int, input().split())) for _ in range(ROWS)]
dist = [[-1] * COLS for _ in range(ROWS)]  # расстояние от (0, 0)
dist[0][0] = 0
moves = ((-1, 0), (1, 0), (0, -1), (0, 1))

queue = deque([(0, 0)])
while queue:
    x1, y1 = queue.popleft()
    if x1 == ROWS - 1 and y1 == COLS - 1:
        break

    for dx, dy in moves:
        if (
            0 <= (x2 := x1 + dx) < ROWS and 
            0 <= (y2 := y1 + dy) < COLS and 
            maze[x2][y2] == 0           and
            dist[x2][y2] == -1
        ):
            dist[x2][y2] = dist[x1][y1] + 1
            queue.append((x2, y2))

answer = dist[ROWS - 1][COLS - 1]
print(answer)
