import numpy as np
import matplotlib.pyplot as plt

def plot_comparison():
    x = np.linspace(0, 1, 500)
    # Расширенный набор значений r
    r_values = [0.2, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 3*np.sqrt(3)/2]
    colors = ['lightgreen', 'green', 'yellowgreen',
              'orange', 'salmon', 'red',
              'purple', 'blue']

    plt.figure(figsize=(12, 8))

    # Построение графиков для каждого r
    for r, c in zip(r_values, colors):
        y = r * x * (1 - x) * (2 - x)
        y_max = np.max(y)
        plt.plot(x, y, label=f'r = {r:.3f} (max ≈ {y_max:.2f})',
                color=c, linewidth=2)

    # Дополнительные элементы
    plt.plot(x, x, 'k--', alpha=0.4, label='y = x')
    peak_x = 1 - np.sqrt(3)/3
    plt.axvline(peak_x, color='gray', ls=':', alpha=0.5,
                label=f'max при x ≈ {peak_x:.3f}')

    plt.title('Кубическое отображение при разных значениях r')
    plt.xlabel('$x_n$')
    plt.ylabel('$x_{n+1}$')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

plot_comparison()