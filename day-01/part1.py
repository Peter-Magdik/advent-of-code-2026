import math

with open("./day-01/input.txt", "r") as f:
    ids = tuple(map(int, f.readlines()))

uniq_ids = set()
uniq_ids_c = 0
id_counts = {}

for id in ids:
    uniq_ids.add(id)

    if len(uniq_ids) > uniq_ids_c:
        uniq_ids_c += 1
        id_counts[id] = 1
    
    else:
        id_counts[id] += 1

top_3_keys = sorted(id_counts, key=id_counts.get, reverse=True)[:3]
result = math.prod(top_3_keys)
print(result)