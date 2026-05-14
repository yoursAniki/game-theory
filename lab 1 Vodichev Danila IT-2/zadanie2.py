import numpy as np
import pandas as pd
from scipy.optimize import linprog

# Модель безопасности для сети (N ≥ 5 узлов)
np.random.seed(35)

nodes = 6

# Ценность узлов
values = np.random.randint(60, 120, nodes)
# Стоимость защиты
coasts = np.random.randint(7, 24, nodes)

prob_success_defended = np.random.uniform(0.2, 0.5, nodes)
prob_success_undefended = np.random.uniform(0.4, 0.8, nodes)

budget = 26

df = pd.DataFrame({
    "Ценность узлов": values,
    "Стоимость защиты": coasts,
    "Вероятность успеха при защите": prob_success_defended,
    "Вероятность успеха без защиты": prob_success_undefended,
})

# Поиск равновесия Штакельберга
def alg_stackelberg(df, budget):
    size = df.shape[0]
    variables = size + 1

    coeff = np.zeros(variables)
    coeff[-1] = 1

    A_ub = []
    b_ub = []

    for i in range(size):
        row = np.zeros(variables)

        V = df["Ценность узлов"][i]
        prob_success_defended = df["Вероятность успеха при защите"][i]
        prob_success_undefended = df["Вероятность успеха без защиты"][i]

        row[i] = V * (prob_success_defended - prob_success_undefended)

        row[-1] = -1

        A_ub.append(row)
        b_ub.append(-V * prob_success_undefended)

    C = df["Стоимость защиты"]

    budget_row = np.zeros(variables)
    budget_row[:size] = C

    A_ub.append(budget_row)
    b_ub.append(budget)

    bounds = [(0, 1)] * nodes + [(0, None)]

    result = linprog(
        coeff,
        A_ub = A_ub,
        b_ub = b_ub,
        bounds = bounds,
        method = "highs"
    )

    x = result.x[:size]
    t = result.x[-1]

    return x, t

print(df)
print("Бюджет:", budget)

x, t = alg_stackelberg(df, budget)

print("Оптимальная стратегия защиты:")

for i in range(nodes):
    print(i, "узел", x[i])

print("Ожидаемые потери:", t)

# Анализ ожидаемого ущерба
losses = []

for i in range(nodes):
    V = df["Ценность узлов"][i]
    X = x[i]
    P_def = df["Вероятность успеха при защите"][i]
    P_no_def = df["Вероятность успеха без защиты"][i]

    Li = V * (X * P_def + (1 - X) * P_no_def)

    losses.append(Li)

attacked_node = np.argmax(losses)

print(f"Атакующим будет выбран узел: {attacked_node}")