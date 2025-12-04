import numpy as np

def find_cycle_length(r, x0=0.5):
    x = x0
    for _ in range(1000):
        x = r * x * (1 - x)

    x_start = x
    for m in range(1, 100):
        x = r * x * (1 - x)
        if abs(x - x_start) < 1e-6:
            return m
    return 0

r_values = [
    2.8, 2.9,
    3.0, 3.1, 3.2, 3.3, 3.4,
    3.45, 3.48, 3.50,
    3.52, 3.54, 3.55,
    3.56, 3.565, 3.569
]

print("Длины циклов:")
for r in r_values:
    length = find_cycle_length(r)
    print(f"r = {r:.3f}: {length}")