import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi
import random

# Визначення функції та межі інтегрування
def f(x):
    return (x**3) + 4

a = 0  # Нижня межа
b = 2  # Верхня межа

# Створення діапазону значень для x
x = np.linspace(0, 2, 400)
y = f(x)

# Створення графіка
fig, ax = plt.subplots()

# Малювання функції
ax.plot(x, y, 'r', linewidth=2)

# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='skyblue', alpha=0.3)

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, 20])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')

# Додавання меж інтегрування та назви графіка
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title('Графік інтегрування f(x) = x^3+4 від ' + str(a) + ' до ' + str(b))
plt.grid()
plt.show()


# Розрахунок за методом Монте-Карло
def monte_carlo(f, a, b, n=1000):
    total_area = 0
    y_max = max(f(x) for x in np.linspace(a, b, 1000))
    for _ in range(n):
        # Генерація випадкових точок
        points = [(random.uniform(a, b), random.uniform(0, y_max)) for _ in range(10000)]

        # Відбір точок, що знаходяться під кривою
        inside_points = [point for point in points if point[1] <= f(point[0])]

        # Розрахуок площі
        M = len(inside_points)
        N = len(points)
        
        area = M / N * ((b - a) * y_max)
        total_area += area
    average_area = total_area / n
    return average_area

# Аналітичний розрахунок
result, error = spi.quad(f, a, b)

print('Початок розрахунку...')
mc_result =monte_carlo(f, a, b)
print('Розрахунок завершено')
diff = abs(result - mc_result)
print('\nРезультати')
print("Аналітичний розрахунок: ", result)
print("Монте-Карло розрахунок: ", mc_result)
print("Різниця між методами: ", diff)

# if __name__ == '__main__':
#     with open('readme.md', 'a', encoding='utf-8') as f:
#         f.write('РЕЗУЛЬТАТИ'.center(50, '-') + '\n')
#         f.write(f"Аналітичний розрахунок: {result}\n")
#         f.write(f"Монте-Карло розрахунок : {mc_result}\n")
#         f.write(f"Різниця між методами: {diff}\n")

