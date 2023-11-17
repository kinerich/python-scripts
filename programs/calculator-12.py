ops = {"+": lambda a, b: a + b, "-": lambda a, b: a - b,
       "*": lambda a, b: a * b, "/": lambda a, b: a / b if b else None}
try:
    expr = input("expr (e.g. 7 + 3): ").split()
    a, op, b = float(expr[0]), expr[1], float(expr[2])
    res = ops.get(op, lambda x, y: None)(a, b)
    print(res if res is not None else "error")
except (EOFError, IndexError, ValueError, ZeroDivisionError):
    print("bad input")
