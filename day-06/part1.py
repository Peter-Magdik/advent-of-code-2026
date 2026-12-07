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

corners = [vertex for vertex, neighbours in graph.items() if len(neighbours) <= 2]

last_visted = None
visited, queue = set(), corners
while queue:
    vertex = queue.pop(0)
    if vertex not in visited:
        last_visted = vertex
        visited.add(vertex)
        queue.extend(graph[vertex] - visited)

print(last_visted)