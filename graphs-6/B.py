N = int(input())
has_in = [False] * N
has_out = [False] * N

graph = [list(map(int, input().split())) for _ in range(N)]

for i in range(N): 
    for j in range(N): 
        if graph[i][j] == 1: 
            has_out[i] = True 
            has_in[j] = True 

sources = [] 
sinks = [] 

for i in range(N): 
    if not has_in[i]: 
        sources.append(i + 1)

for i in range(N): 
    if not has_out[i]: 
        sinks.append(i + 1)

for lst in [sources, sinks]: 
    print(len(lst)) 
    for item in lst: 
        print(item)
