import numpy as np
import matplotlib.pyplot as plt

def plot_lamerei(r, x0, steps=15):
    plt.figure(figsize=(10, 10))

    x = np.linspace(0, 1, 200)
    y = r * x * (1 - x)

    plt.plot(x, y, 'b-', linewidth=2, label='f(x)')
    plt.plot(x, x, 'k--', alpha=0.5, label='y=x')

    x_curr = x0
    for _ in range(steps):
        x_next = r * x_curr * (1 - x_curr)
        plt.plot([x_curr, x_curr], [x_curr, x_next], 'r-', alpha=0.7)
        plt.plot([x_curr, x_next], [x_next, x_next], 'g-', alpha=0.7)
        x_curr = x_next

    plt.title(f'Лестница Ламерея (r={r})')
    plt.xlabel('$x_n$')
    plt.ylabel('$x_{n+1}$')
    plt.grid(alpha=0.3)
    plt.axis('square')
    plt.xlim(-0.1, 1.1)
    plt.ylim(-0.1, 1.1)
    plt.legend()
    plt.show()

def demonstrate():
    regimes = [(2.8, "Точка"), (3.2, "Период 2"),
               (3.5, "Период 4"), (3.9, "Хаос")]

    for r, desc in regimes:
        print(f"{desc}: r = {r}")
        plot_lamerei(r, 0.4)

demonstrate()