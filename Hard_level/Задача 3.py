import numpy as np

def find_cycle_length(r, x0=0.4):
    x = x0
    for _ in range(1000):
        x = r * x * (1-x) * (2-x)

    x_start = x
    for m in range(1, 100):
        x = r * x * (1-x) * (2-x)
        if abs(x - x_start) < 1e-6:
            return m
    return 0

r_values = [
    1.5, 1.6, 1.7, 1.8, 1.9,
    2.0, 2.1, 2.2, 2.3, 2.4, 2.5
]

print("Длины циклов:")
for r in r_values:
    length = find_cycle_length(r)
    print(f"r = {r:.3f}: {length}")