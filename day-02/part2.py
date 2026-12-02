from collections import Counter

WAYPOINTS = "roygbv"
CYCLE_LEN = len(WAYPOINTS)

with open("./day-02/input.txt", "r") as f:
    program = f.readline().strip()

counts = Counter(program)
result = CYCLE_LEN * counts["r"]
counts["r"] = 0

current_idx = 0

for _ in range(CYCLE_LEN - 1):
    for distance in range(CYCLE_LEN - 1, 0, -1):
        next_idx = (current_idx + distance) % CYCLE_LEN
        color = WAYPOINTS[next_idx]

        if counts[color] == 0:
            continue

        result += distance + CYCLE_LEN * (counts[color] - 1)
        counts[color] = 0
        current_idx = next_idx
        break

print(result)