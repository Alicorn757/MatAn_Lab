import numpy as np
import matplotlib.pyplot as plt

def plot_fixed_points_strict():
    # Строго положительные x
    x = np.linspace(0.001, 1, 400)

    r_values = [0.5, 0.8, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    colors = ['lightgreen', 'green', 'orange',
              'red', 'purple', 'blue',
              'brown', 'black']

    plt.figure(figsize=(10, 6))

    # Биссектриса
    plt.plot(x, x, 'k-', lw=1, label='y = x', alpha=0.5)

    for r, c in zip(r_values, colors):
        y = r * x * (1 - x)
        plt.plot(x, y, c, label=f'r = {r}', lw=2)

        # Отмечаем ненулевые неподвижные точки
        if r > 1:
            x2 = 1 - 1/r
            plt.plot(x2, x2, 'ro', markersize=4)

    plt.title('Неподвижные точки логистического отображения')
    plt.xlabel('$x_n$')
    plt.ylabel('$x_{n+1}$')
    plt.grid(True, alpha=0.3)
    plt.legend(bbox_to_anchor=(1.05, 1))
    plt.tight_layout()
    plt.show()

plot_fixed_points_strict()