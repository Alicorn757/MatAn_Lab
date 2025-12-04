import numpy as np
import matplotlib.pyplot as plt

def plot_oscillating_convergence():
    # Параметры
    r = 2.8
    x0 = 0.9
    n_steps = 30
    x_star = 1 - 1/r

    # Генерация последовательности
    x = np.zeros(n_steps)
    x[0] = x0
    for i in range(n_steps-1):
        x[i+1] = r * x[i] * (1 - x[i])

    # Создаем два графика
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # График 1: Временной ряд
    t = np.arange(n_steps)
    ax1.plot(t, x, 'k-', alpha=0.2, label='Траектория')
    ax1.plot(t[::2], x[::2], 'ro-', label='Чётные (убывают)')
    ax1.plot(t[1::2], x[1::2], 'bo-', label='Нечётные (возрастают)')
    ax1.axhline(x_star, color='g', ls='--', label=f'$x^*={x_star:.3f}$')

    ax1.set_title('Сходимость подпоследовательностей')
    ax1.set_xlabel('n')
    ax1.set_ylabel('$x_n$')
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # График 2: Диаграмма Ламерея
    xx = np.linspace(0, 1, 200)
    yy = r * xx * (1 - xx)
    ax2.plot(xx, yy, 'k-', label='$f(x)$')
    ax2.plot(xx, xx, 'k--', alpha=0.5, label='$y=x$')

    # Рисуем "паутину"
    x_current = x0
    for i in range(5):  # Первые 5 итераций
        y_next = r * x_current * (1 - x_current)
        ax2.plot([x_current, x_current], [x_current, y_next], 'r-', alpha=0.5)
        ax2.plot([x_current, y_next], [y_next, y_next], 'b-', alpha=0.5)
        x_current = y_next

    ax2.plot(x_star, x_star, 'go', label=f'$x^*$')
    ax2.set_title('Диаграмма Ламерея')
    ax2.set_xlabel('$x_n$')
    ax2.set_ylabel('$x_{n+1}$')
    ax2.grid(True, alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.show()

plot_oscillating_convergence()