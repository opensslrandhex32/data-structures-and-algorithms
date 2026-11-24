from collections import deque


ROWS, COLS = map(int, input().split())
maze = [list(map(int, input().split())) for _ in range(ROWS)]
visited = {(0, 0)}
moves = ((-1, 0), (1, 0), (0, -1), (0, 1))
answer = -1

queue = deque([(0, 0, 0)])
while queue and answer == -1:
    x1, y1, tilts = queue.popleft()
    for dx, dy in moves:
        x_last, y_last = x1, y1
        x2, y2 = x1 + dx, y1 + dy
        while 0 <= x2 < ROWS and 0 <= y2 < COLS:
            cell = maze[x2][y2]
            if cell == 1:
                break
            if cell == 2:
                answer = tilts + 1
                break
            x_last, y_last = x2, y2
            x2 += dx
            y2 += dy

        if answer != -1:
            break

        last = (x_last, y_last) 
        if last not in visited: 
            visited.add(last) 
            queue.append((*last, tilts + 1))


print(answer)
