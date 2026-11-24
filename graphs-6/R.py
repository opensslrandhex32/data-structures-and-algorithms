from collections import deque

ROWS, COLS = map(int, input().split())
paper = [list(input().strip()) for _ in range(ROWS)]
pieces = 0
moves = ((-1, 0), (1, 0), (0, -1), (0, 1))

for x in range(ROWS):
    for y in range(COLS):
        if paper[x][y] != "#":
            continue

        paper[x][y] = "."
        pieces += 1
        queue = deque([(x, y)])
        while queue:
            x1, y1 = queue.popleft()
            for dx, dy in moves:
                x2, y2 = x1 + dx, y1 + dy
                if (
                    0 <= x2 < ROWS  and
                    0 <= y2 < COLS  and
                    paper[x2][y2] == "#"
                ):
                    paper[x2][y2] = "."
                    queue.append((x2, y2))

print(pieces)
