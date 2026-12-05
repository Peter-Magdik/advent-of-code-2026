with open("./day-04/input.txt", "r") as f:
    barcodes: list[str] = [barcode.strip() for barcode in f]

result: int = 0

for barcode in barcodes:
    bcode_len = len(barcode)
    for p_size in range(1, bcode_len):
        for idx in range(p_size):
            expected = barcode[idx]
            mul = 1
            valid = True
            
            while p_size * mul + idx < bcode_len:
                if expected != barcode[p_size * mul + idx] and barcode[p_size * mul + idx] != "?":
                    if expected == "?": expected = barcode[p_size * mul + idx]
                    else: 
                        valid = False
                        break
                mul += 1

            if not valid: break
        else:
            result += p_size
            break
    else:
        result += bcode_len

print(result)