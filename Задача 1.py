import numpy as np
import matplotlib.pyplot as plt

def logistic(r, x0, steps=30):
    x = [x0]
    for _ in range(steps - 1):
        x.append(r * x[-1] * (1 - x[-1]))
    return x

# Параметры
x0 = 0.7
r_vals = [0.5, 0.75, 1.0]

# График
plt.figure(figsize=(12, 4))

# Временные ряды
plt.subplot(1, 2, 1)
for r in r_vals:
    x = logistic(r, x0)
    plt.plot(x, 'o-', label=f'r={r}', alpha=0.7)

plt.axhline(0, color='k', linewidth=0.5, linestyle='--')
plt.axhline(1, color='r', linewidth=0.5, linestyle='--')
plt.axhline(0.25, color='g', linewidth=0.5, linestyle=':')
plt.xlabel('n')
plt.ylabel('$x_n$')
plt.title('Сходимость к нулю')
plt.legend()
plt.grid(alpha=0.3)

# Cobweb для r=1
plt.subplot(1, 2, 2)
r = 1.0
x = logistic(r, x0, 12)

t = np.linspace(0, 1, 200)
plt.plot(t, r*t*(1-t), 'b-', linewidth=2, label='$f(x)$')
plt.plot(t, t, 'k--', alpha=0.5, label='$y=x$')

for i in range(len(x)-1):
    plt.plot([x[i], x[i]], [x[i], x[i+1]], 'r-', alpha=0.5, linewidth=0.7)
    plt.plot([x[i], x[i+1]], [x[i+1], x[i+1]], 'r-', alpha=0.5, linewidth=0.7)

plt.plot(x[0], 0, 'go', markersize=8)
plt.xlabel('$x_n$')
plt.ylabel('$x_{n+1}$')
plt.title(f'Cobweb diagram (r={r})')
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# Проверка
print("Проверка:")
for r in [0.5, 1.0]:
    x = logistic(r, x0)
    print(f"r={r}: min={min(x):.4f}, max={max(x):.4f}, предел≈{x[-1]:.6f}")
