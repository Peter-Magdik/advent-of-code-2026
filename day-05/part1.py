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

layers = [{0}]

for idx in range(3):
    new_layer = set()
    for number in layers[idx]:
        for cmd in commands:
            new_layer.add(cmd(number))
    layers.append(new_layer)

result = sum(set().union(*layers))
print(result)