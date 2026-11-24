n, m = map(int, input().split())
edges = set()

for _ in range(m):
    first, second = map(int, input().split())
    if first != second:
        edges.add((min(first, second), max(first, second)))

print("YES" if len(edges) == n * (n - 1) // 2 else "NO")
