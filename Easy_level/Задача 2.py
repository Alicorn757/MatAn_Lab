import numpy as np
import matplotlib.pyplot as plt

def plot_logistic_map_function():
    # Создаем массив значений x от 0 до 1 (наше x_{n-1})
    x = np.linspace(0, 1, 500)

    # Выберем несколько показательных значений r
    # r=0.5 (вымирание), r=2 (стабильность), r=3.8 (хаос/высокая гора)
    r_values = [0.5, 1.5, 2.5, 3.5, 4.0]

    plt.figure(figsize=(10, 7))

    # Рисуем параболы
    for r in r_values:
        y = r * x * (1 - x)
        plt.plot(x, y, label=f'r = {r}', linewidth=2)

    # Рисуем биссектрису y = x (для наглядности неподвижных точек)
    plt.plot(x, x, 'k--', alpha=0.3, label='y = x (биссектриса)')

    # Оформление
    plt.title('График функции последования $x_n = r x_{n-1} (1 - x_{n-1})$', fontsize=14)
    plt.xlabel('Значение $x_{n-1}$ (текущее)', fontsize=12)
    plt.ylabel('Значение $x_n$ (следующее)', fontsize=12)
    plt.xlim(0, 1)
    plt.ylim(0, 1.1) # Чуть выше 1, чтобы видеть пик при r=4
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()

    plt.show()

plot_logistic_map_function()
