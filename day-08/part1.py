with open("./day-08/input.txt", "r") as f:
    seed = f.readline().strip().split("Seed: ")[1]
    start_idx = int(f.readline().strip().split("Password start: ")[1]) - 1
    length = int(f.readline().strip().split("Password length: ")[1])

idx = 0
size = 1
while len(seed) < (start_idx + length):
    seed += ''.join(reversed(seed[idx : idx+size]))
    
    idx += 1
    size += 1

print(seed[start_idx : start_idx+length])