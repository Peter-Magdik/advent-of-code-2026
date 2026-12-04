bit_list: list[int] = []
with open("./day-03/input.txt", "r") as f:
    for line in f:
        bit_list.append(int(line.replace('#', '1').replace('.', '0'), 2))

result: int = 0
BIT_LIST_LEN = len(bit_list)

for row in range(BIT_LIST_LEN):
    for delta_row in range(1, BIT_LIST_LEN - row):
        for delta_col in range(BIT_LIST_LEN - row - delta_row):
            row_a = bit_list[row]
            row_b = bit_list[row + delta_row] << delta_col
            row_d = bit_list[row + delta_col] >> delta_row

            if delta_row >= delta_col:
                row_c = bit_list[row + delta_row + delta_col] >> (delta_row - delta_col)
            else:
                row_c = bit_list[row + delta_row + delta_col] << (delta_col - delta_row)

            result += (row_a & row_b & row_c & row_d).bit_count()

print(result)