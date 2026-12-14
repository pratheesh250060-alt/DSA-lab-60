graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8},
    'D': {'B': 5, 'C': 8}
}

dist = {v: float('inf') for v in graph}
dist['A'] = 0

visited = []

for i in range(len(graph)):
    min_dist = float('inf')
    u = None

    for v in graph:
        if v not in visited and dist[v] < min_dist:
            min_dist = dist[v]
            u = v

    if u is None:
        break

    visited.append(u)

    for v, w in graph[u].items():
        if v not in visited:
            dist[v] = min(dist[v], dist[u] + w)

print("Shortest distances from A:")

for v in dist:
    print(v, ":", dist[v])
