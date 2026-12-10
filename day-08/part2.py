from math import isqrt


def sum_n(n: int) -> int:
    return (n *(n+1))//2

with open("./day-08/input.txt", "r") as f:
    seed = f.readline().strip().split("Seed: ")[1]
    start_idx = int(f.readline().strip().split("Password start: ")[1]) + 100_000_000_000_000
    length = int(f.readline().strip().split("Password length: ")[1])

solution = ""
L = len(seed)

for position in range(start_idx, start_idx + length):
    pos = position
    while pos > L:
        dist = pos - L
        
        steps = isqrt(2*dist)
        while sum_n(steps) < dist: steps += 1
        
        start_step_pos = L + sum_n(steps-1) + 1
        
        offset = pos - start_step_pos
        pos = 2 * steps - 1 - offset 
    
    solution += seed[pos-1]

print(solution)