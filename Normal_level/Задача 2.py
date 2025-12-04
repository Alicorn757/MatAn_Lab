import numpy as np
import matplotlib.pyplot as plt

def plot_monotonic_convergence():
    # Параметры
    r_values = [0.3, 0.6, 0.9]
    x0 = 0.8
    n_steps = 30

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    colors = ['green', 'blue', 'red']

    # Временной ряд
    for r, color in zip(r_values, colors):
        x = np.zeros(n_steps)
        x[0] = x0
        for i in range(n_steps - 1):
            x[i+1] = r * x[i] * (1 - x[i])

        ax1.plot(range(n_steps), x, f'{color}',
                marker='o', label=f'r = {r}', alpha=0.7)

    ax1.set_title('Сходимость к нулю')
    ax1.set_xlabel('n')
    ax1.set_ylabel('$x_n$')
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # Диаграмма Ламерея
    x = np.linspace(0.001, 1, 200)
    for r, color in zip(r_values, colors):
        y = r * x * (1 - x)
        ax2.plot(x, y, color=color, label=f'r = {r}')

    ax2.plot(x, x, 'k--', alpha=0.5, label='y = x')
    ax2.set_title('Диаграмма Ламерея')
    ax2.set_xlabel('$x_n$')
    ax2.set_ylabel('$x_{n+1}$')
    ax2.grid(True, alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.show()

plot_monotonic_convergence()