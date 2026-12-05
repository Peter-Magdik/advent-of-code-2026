from collections.abc import Callable

commands: list[Callable[[int], int]] = []

with open("./day-05/input.txt", "r") as f:
    
    for cmd in f.readline().strip().split():
        if cmd.startswith("[*"):
            multiplier = int(cmd[2:-1])
            fun = lambda num, mul=multiplier: num * mul
        elif cmd.startswith("[/"):
            divider = int(cmd[2:-1])
            fun = lambda num, div=divider: num // div
        elif "->" in cmd:
            replacers = cmd[1:-1].split("->")
            fun = lambda num, rep=replacers: int(str(num).replace(rep[0], rep[1]))
        elif cmd == "[oct]":
            fun = lambda num: int(f"{num:o}")
        elif cmd == "[bksp]":
            fun = lambda num: num // 10
        else:
            append_num = int(cmd[1:-1])
            fun = lambda num, apnd=append_num: num * 10 + apnd

        commands.append(fun)


current = {0}
visited = {0}

while current:
    new_layer = set()
    for number in current:
        for cmd in commands:
            new_number = cmd(number)
            if new_number < 10000 and new_number not in visited:
                new_layer.add(new_number)
    
    current = new_layer - current
    visited = visited.union(current)

result = sum(visited)
print(result)