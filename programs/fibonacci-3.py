n = 16
a, b = 0, 1
for _ in range(n):
    a, b = b, a + b
print(f"fib({n}) = {a}")
