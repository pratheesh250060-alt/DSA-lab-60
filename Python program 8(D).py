
graph = {
    'A': {'B': 2, 'C': 3},
    'B': {'A': 2, 'C': 1, 'D': 4},
    'C': {'A': 3, 'B': 1, 'D': 5},
    'D': {'B': 4, 'C': 5}
}

visited = ['A']
cost = 0

while len(visited) < len(graph):
    minimum = float('inf')

    for u in visited:
        for v, w in graph[u].items():
            if v not in visited and w < minimum:
                minimum = w
                edge = (u, v)

    print(edge[0], "-", edge[1], ":", minimum)
    visited.append(edge[1])
    cost += minimum

print("Minimum Cost:", cost)
