bit_list: list[int] = []
with open("./day-03/input.txt", "r") as f:
    for line in f:
        bit_list.append(int(line.replace('#', '1').replace('.', '0'), 2))

result: int = 0

for line_idx, bits in enumerate(bit_list):
    for size in range(1, len(bit_list) - line_idx):
        common = (bits & bit_list[line_idx + size])
        result += (common & (common << size)).bit_count()

print(result)