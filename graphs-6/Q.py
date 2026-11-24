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
        last_x, last_y = x1, y1 # мы можем сделать break до if cell == 1, а можем после. поэтому надо обновлять last_x, last_y два раза
        x2, y2 = x1 + dx, y1 + dy
        while 0 <= x2 < ROWS and 0 <= y2 < COLS:
            cell = maze[x2][y2]
            if cell == 1:
                break
            if cell == 2:
                answer = tilts + 1
                break

            last_x, last_y = x2, y2
            x2 += dx
            y2 += dy

        if answer != -1: # вып-ся только при вып-нии if cell == 2
            break

        last = (last_x, last_y)
        if last not in visited:
            visited.add(last)
            queue.append((last_x, last_y, tilts + 1))

print(answer)
