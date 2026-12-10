# code architctur is bit overkill I was not prepared for it work on simplified version

from collections import deque

Coord = tuple[int, int]


def BFS(start: Coord, total_shelters: int, map: list[str]) -> dict[Coord, int]:
    STATION_CHAR = "S"
    WALL_CHAR = "#"
    #ROBOT_CHAR = "@"
    #ROAD_CHAR = "."

    DIRECTIONS = ((-1, 0), (0, 1), (1, 0), (0, -1))

    visited = {start}
    queue: deque[tuple[int, int, int]] = deque([(start[0], start[1], 0)])
    distances: dict[Coord, int] = {}
    
    while queue:
        x, y, dist = queue.popleft()
        if map[y][x] == STATION_CHAR:
            distances[(x,y)] = dist
            if len(distances) == total_shelters: break

        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            if map[ny][nx] != WALL_CHAR and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, dist+1))
    
    return distances

def find_starts(region: list[str]) -> list[Coord]:
    ROBOT_CHAR = "@"
    starts = []

    for y, line in enumerate(region):
        for x, char in enumerate(line):
            if char == ROBOT_CHAR:
                starts.append((x,y))

    return starts


regions: list[list[str]] = [[]]
index = 0

with open("./day-10/input.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            index += 1
            regions.append([])
            continue

        regions[index].append(line)

solution = 1
for region in regions:
    starts = find_starts(region)
    distances_map = [BFS(start, len(starts), region) for start in starts]
    solution *= sum([sum(distances.values()) for distances in distances_map])

print(solution)