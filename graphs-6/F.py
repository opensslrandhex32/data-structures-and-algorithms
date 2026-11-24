def dfs(vertex, matrix, state):
    state[vertex] = 1
    for neighbor, edge in enumerate(matrix[vertex]):
        if edge:
            if state[neighbor] == 1:
                return True
            if state[neighbor] == 0 and dfs(neighbor, matrix, state):
                return True

    state[vertex] = 2
    return False


n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

# состояния: 0 — не посещена, 1 — в процессе, 2 — обработана
state = [0] * n
answer = 0
for vertex in range(n):
    if state[vertex] == 0 and dfs(vertex, matrix, state):
        answer = 1
        break

print(answer)