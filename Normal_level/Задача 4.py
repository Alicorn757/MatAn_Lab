import numpy as np
import matplotlib.pyplot as plt

def analyze_cubic_map():
    # Создаем два графика
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # График 1: Временные ряды
    x0 = 0.1
    n_steps = 50
    r_values = [0.3, 0.45, 0.49, 0.51, 0.8]
    colors = ['blue', 'green', 'cyan', 'orange', 'red']

    for r, color in zip(r_values, colors):
        x = np.zeros(n_steps)
        x[0] = x0
        for i in range(n_steps - 1):
            x[i+1] = r * x[i] * (1 - x[i]) * (2 - x[i])

        label = f'r = {r}'
        if r < 0.5:
            label += ' (→0)'
        else:
            x_star = (3 - np.sqrt(1 + 4/r))/2
            label += f' (→{x_star:.2f})'

        ax1.plot(range(n_steps), x, '-', color=color,
                label=label, alpha=0.7)

    ax1.set_title('Временные ряды')
    ax1.set_xlabel('n')
    ax1.set_ylabel('$x_n$')
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # График 2: Отображение и диагональ
    x = np.linspace(0, 1, 200)
    r_plot = [0.3, 0.45, 0.8]
    colors = ['blue', 'green', 'red']

    for r, color in zip(r_plot, colors):
        y = r * x * (1 - x) * (2 - x)
        ax2.plot(x, y, color=color, label=f'r = {r}')

    ax2.plot(x, x, 'k--', alpha=0.5, label='y = x')
    ax2.set_title('Отображение $rx(1-x)(2-x)$')
    ax2.set_xlabel('$x_n$')
    ax2.set_ylabel('$x_{n+1}$')
    ax2.grid(True, alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.show()

analyze_cubic_map()