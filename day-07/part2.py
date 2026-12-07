import sympy as sp
from collections.abc import Callable

Coord = tuple[int, int]
Instruction = list[str], Callable[..., Coord] #list of dependencies, lambda for calculating coords with those dependencies
Rule = tuple[str, Instruction]

def decode(target: str, instruction: str) -> list[Rule]:
    if instruction.startswith("at"):
        x, y = map(int, instruction[3:].split(","))
        return [(target, [], lambda x=x, y=y: (x, y))]
    
    if "from" in instruction:
        deltas, dep = instruction.split(" from ")
        dx, dy = tuple(map(int, deltas.split(",")))
        return [
            (target, [dep], lambda p, dx=dx, dy=dy: (p[0] + dx, p[1] + dy)),
            (dep, [target], lambda p, dx=dx, dy=dy: (p[0] - dx, p[1] - dy)),
        ]
    
    if instruction.startswith("between"):
        d1, d2 = instruction[8:].split(" and ")
        return [
            (target, [d1, d2], lambda p1, p2: ((p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2)),
            (d1, [target, d2], lambda pt, p2: ((2 * pt[0] - p2[0]), (2 * pt[1] - p2[1]))),
            (d2, [target, d1], lambda pt, p1: ((2 * pt[0] - p1[0]), (2 * pt[1] - p1[1])))
        ]
    
    raise RuntimeError(f"Couldnt decode: {instruction}")

rules: list[Rule] = []

with open("./day-07/input.txt", "r") as f:
    for line in f:
        inst_id, inst = line.strip().split(" is ", 1)
        rules.extend(decode(inst_id, inst))

resolved: dict[str, Coord] = {}

while "X" not in resolved:
    stop = True
    
    for target, deps, f in rules:
        if target in resolved or any(dep not in resolved for dep in deps):
            continue
        coords = f(*(resolved[d] for d in deps))
        resolved[target] = coords
        stop = False
    
    if stop: break

x, y = resolved["X"]
print(f"{x},{y}")