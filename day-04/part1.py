def is_valid_period(barcode: str, p_size: int) -> bool:
    for idx in range(p_size):
        expected = "?"
        
        for position in range(idx, len(barcode), p_size):
            char = barcode[position]
            if char == "?":
                continue
            if expected == "?":
                expected = char
            elif expected != char:
                return False
                
    return True


with open("./day-04/input.txt", "r") as f:
    barcodes: list[str] = [barcode.strip() for barcode in f]

result: int = 0

for barcode in barcodes:
    bcode_len = len(barcode)
    for p_size in range(1, bcode_len):
        if is_valid_period(barcode, p_size):
            result += p_size
            break
    else:
        result += bcode_len

print(result)