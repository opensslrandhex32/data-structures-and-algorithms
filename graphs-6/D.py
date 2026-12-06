def dfs(vertex, graph, visited: set):
    visited.add(vertex)
    count = 1
    for neighbor, edgeExists in enumerate(graph[vertex]):
        if edgeExists and neighbor not in visited:
            count += dfs(neighbor, graph, visited)
    return count


N, S = map(int, input().split())
graph = [list(map(int, input().split())) for _ in range(N)]

print(dfs(S - 1, graph, set()))
