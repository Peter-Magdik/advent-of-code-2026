with open("./day-02/input.txt", "r") as f:
    program: str = f.readline()

position: dict[str, int] = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}

current: int = 0
result = 0
for waypoint in program:
    next: int = position[waypoint]
    result += next - current
    
    if current >= next:
        result += 6

    current = next

print(result)    