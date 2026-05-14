import numpy as np
from numpy import ndarray
import matplotlib.pyplot as plt
from scipy.optimize import linprog

# Случайная платёжная матрицу A размера n×m (n > 10, m > 10)
# Элементы матрицы — целые числа в диапазоне [−100, 100]
np.random.seed(35)

n, m = 60, 60
payment_matrix = np.random.randint(-100, 101, size=(n, m))

# Алгоритм Брауна-Робинсона
def alg_brown_robinson(matrix: ndarray, iterations):
    i = 0
    j = 0

    n, m = matrix.shape

    count_a = np.zeros(n)
    count_b = np.zeros(m)
    sum_a = np.zeros(n)
    sum_b = np.zeros(m)

    count_a[i] += 1
    count_b[j] += 1

    lower_prices = []
    upper_prices = []

    for k in range(1, iterations):
        sum_a += matrix[:, j]
        sum_b += matrix[i, :]

        i = np.argmax(sum_a)
        j = np.argmin(sum_b)

        count_a[i] += 1
        count_b[j] += 1

        lower_price = np.max(sum_a) / k
        lower_prices.append(lower_price)
        upper_price = np.min(sum_b) / k
        upper_prices.append(upper_price)
    
    min_value = np.max(sum_a) / iterations
    max_value = np.min(sum_b) / iterations
    game_value = (min_value + max_value) / 2

    return game_value, lower_prices, upper_prices

# Решение линейным программированием
def linear_prog(matrix: ndarray):
    n, m = matrix.shape

    shift = abs(matrix.min()) + 1
    shifted_matrix = matrix + shift

    coeff = np.ones(n)
    A_ub = -shifted_matrix.T
    b_ub = -np.ones(m)
    variable_bounds = [(0, None)] * n

    res = linprog(
        coeff,
        A_ub = A_ub,
        b_ub = b_ub,        
        bounds = variable_bounds,
        method = "highs"
    )

    x = res.x

    return 1 / np.sum(x) - shift

game_value, lower_prices, upper_prices = alg_brown_robinson(payment_matrix, 50000)

print("Метод Брауна-Робинсона:")
print("Цена игры:", game_value)

# Вывод графика
plt.figure()
plt.plot(lower_prices, label="Нижняя цена игры")
plt.plot(upper_prices, label="Верхняя цена игры")
plt.ylabel("Цена игры")
plt.xlabel("Итерация")
plt.title("График сходимости нижней и верхней цены игры.")
plt.legend()
plt.grid()

linear_value = linear_prog(payment_matrix)

print("Метод линейного программирования:")
print("Цена игры:", linear_value)

plt.show()