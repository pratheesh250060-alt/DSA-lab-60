graph = [
    (2, 'A', 'B'),
    (3, 'A', 'C'),
    (1, 'B', 'C'),
    (4, 'B', 'D'),
    (5, 'C', 'D')
]

graph.sort()

parent = {}

def find(v):
    if v not in parent:
        parent[v] = v

    if parent[v] != v:
        parent[v] = find(parent[v])

    return parent[v]

cost = 0

for w, u, v in graph:
    a = find(u)
    b = find(v)

    if a != b:
        print(u, "-", v, ":", w)
        parent[a] = b
        cost += w

print("Minimum Cost:", cost)
