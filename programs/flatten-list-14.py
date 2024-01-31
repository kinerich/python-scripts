nested = [1, [2, [3, 4], 5], [6, [7, 8]]]

def flat(x):
    out = []
    for i in x:
        out += flat(i) if isinstance(i, list) else [i]
    return out

print(flat(nested))
