from collections.abc import Callable

Coord = tuple[int, int]

def decode(instruction: str) -> tuple[list[str], Callable[..., Coord]]:
    if instruction.startswith("at"):
        x, y = map(int, instruction[3:].split(","))
        return [], lambda: (x, y)
    
    if "from" in instruction:
        deltas, dep = instruction.split(" from ")
        dx, dy = tuple(map(int, deltas.split(",")))
        return [dep], lambda coords: (coords[0] + dx, coords[1] + dy)
    
    if instruction.startswith("between"):
        deps = instruction[8:].split(" and ")
        return deps, lambda coords1, coords2: ((coords1[0] + coords2[0]) // 2, (coords1[1] + coords2[1]) // 2)
    
    raise RuntimeError(f"Couldnt decode: {instruction}")

instructions: dict[str, str] = {}

with open("./day-07/input.txt", "r") as f:
    for line in f:
        inst_id, inst = line.strip().split(" is ", 1)
        instructions[inst_id] = inst

resolved: dict[str, Coord] = {}
stack: list[str] = ["SHOVEL"]

while stack:
    node = stack[-1]
    if node in resolved:
        stack.pop()
        continue

    deps, fn = decode(instructions[node])
    missing = [d for d in deps if d not in resolved]

    if missing:
        stack.extend(missing)
    else:
        resolved[node] = fn(*(resolved[d] for d in deps))
        stack.pop()

x, y = resolved["SHOVEL"]
print(f"{x},{y}")