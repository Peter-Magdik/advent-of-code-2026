import math

graph = {}

with open("./day-06/input.txt", "r") as f:
    for line in f:
        vertex, neighbours = line.strip().split("-")
        neighbours = set(map(int,neighbours.split(",")))
        vertex = int(vertex)

        if vertex not in graph:
            graph[vertex] = neighbours
        else:
            graph[vertex] = graph[vertex].union(neighbours)

        for neighbour in neighbours:
            if neighbour not in graph:
                graph[neighbour] = {vertex}
            else:
                graph[neighbour].add(vertex)

n = math.isqrt(len(graph))
grid = [[0] * n for _ in range(n)]

corner = next(vertex for vertex, neighbours in graph.items() if len(neighbours) <= 2)
neighbour = next(iter(graph[corner]))
visited = set()

grid[0][0] = corner
grid[0][1] = neighbour
visited.update([corner, neighbour])

# with significant help from AI

for c in range(2, n):
    prev = grid[0][c - 1]
    nxt = next(v for v in graph[prev] - visited if len(graph[v]) <= 3)
    grid[0][c] = nxt
    visited.add(nxt)

for r in range(1, n):
    grid[r][0] = next(iter(graph[grid[r-1][0]] - visited))
    visited.add(grid[r][0])

    for c in range(1, n):
        common = (graph[grid[r-1][c]].intersection(graph[grid[r][c-1]])) - visited
        grid[r][c] = next(iter(common))
        visited.add(grid[r][c])

pos = {grid[r][c]: (r, c) for r in range(n) for c in range(n)}

transforms = [
    lambda r, c: (r, c),
    lambda r, c: (r, -c),
    lambda r, c: (-r, c),
    lambda r, c: (-r, -c),
    lambda r, c: (c, r),
    lambda r, c: (c, -r),
    lambda r, c: (-c, r),
    lambda r, c: (-c, -r),
]

for t in transforms:
    x1, y1 = t(*pos[1])
    dx, dy = 47 - x1, 30 - y1

    x2, y2 = t(*pos[2])
    x3, y3 = t(*pos[3])

    if (x2 + dx, y2 + dy) == (29, 59) and (x3 + dx, y3 + dy) == (56, 35):
        tx, ty = t(*pos[2026])
        print(f"{tx + dx},{ty + dy}")
        break