# Assisted by AI, mostly with how to operate with sympy library
import sympy as sp


def decode(target: str, instruction: str) -> tuple[sp.Eq]:
    if instruction.startswith("at"):
        x, y = map(int, instruction[3:].split(","))
        return sp.Eq(sp.Symbol(target), x), sp.Eq(sp.Symbol(target), y)
    
    if "from" in instruction:
        deltas, dep = instruction.split(" from ")
        dx, dy = tuple(map(int, deltas.split(",")))
        return (
            sp.Eq(sp.Symbol(target), sp.Symbol(dep) + dx), 
            sp.Eq(sp.Symbol(target), sp.Symbol(dep) + dy)
        )
    
    if instruction.startswith("between"):
        d1, d2 = instruction[8:].split(" and ")
        return (
            sp.Eq(2 * sp.Symbol(target), sp.Symbol(d1) + sp.Symbol(d2)), 
            sp.Eq(2 * sp.Symbol(target), sp.Symbol(d1) + sp.Symbol(d2))
        )
    
    raise RuntimeError(f"Couldnt decode: {instruction}")

eqs_x = []
eqs_y = []
symbols = []

with open("./day-07/input.txt", "r") as f:
    for line in f:
        inst_id, inst = line.strip().split(" is ", 1)
        eqs = decode(inst_id, inst)
        symbols.extend(eqs[0].free_symbols)
        eqs_x.append(eqs[0])
        eqs_y.append(eqs[1])

symbols = tuple(set(symbols))

sol_x = sp.linsolve(eqs_x, symbols)
sol_y = sp.linsolve(eqs_y, symbols)

dict_x = dict(zip(symbols, next(iter(sol_x))))
dict_y = dict(zip(symbols, next(iter(sol_y))))

x = dict_x[sp.Symbol("X")]
y = dict_y[sp.Symbol("X")]

print(f"{x},{y}")