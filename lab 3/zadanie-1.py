import pandas as pd
from scipy.optimize import linprog
import numpy as np

c = np.array([-12, -10, -13, -9, -16, -11]) # -1 * F for maximization

A_ub = np.array([
    [ 3,  4,  2,  5,  2,  6], # Development
    [ 2,  3,  1,  4,  1,  5], # Testing
    [15, 20, 10, 25,  8, 30], # Budget
    [-1, -1, -1,  0,  0,  0], # MVP Subsystem A
    [ 0,  0,  0, -1, -1, -1], # MVP Subsystem B
    [ 1,  0,  0,  1,  0,  0]  # Architectural limit
])

b_ub = np.array([230, 170, 950, -16, -13, 18])
bounds = [(0, None)] * 6

res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs') # Solving the base problem

# Sensitivity analysis
b_ub_new = b_ub.copy()
b_ub_new[2] = 950 * 1.1
res_new = linprog(c, A_ub=A_ub, b_ub=b_ub_new, bounds=bounds, method='highs')

# Ouptut results
if res.success:
    print("Оптимальный план")
    print("Максимальный ROI:", -res.fun)

    plan_df = pd.DataFrame({
        'Модуль': ['x1', 'x2', 'x3', 'x4', 'x5', 'x6'],
        'Количество': res.x.round(2)
    })

    print(plan_df.to_string(index=False), "\n")

    print("Двойственные оценки")
    shadow_prices = -res.ineqlin.marginals
    slacks = res.ineqlin.residual

    constraints = ['Разработка', 'Тестирование', 'Бюджет', 'MVP А (>=16)', 'MVP Б (>=13)', 'Архитектура']

    dual_df = pd.DataFrame({
        'Ограничение': constraints,
        'Остаток ресурса': slacks.round(2),
        'Теневая цена (y)': shadow_prices.round(2)
    })
    print(dual_df.to_string(index=False), "\n")

    print("Анализ чувствительности")

    print("Новый бюджет: 1045 у.е.")

    print("Новый ROI:", -res_new.fun)
    print("Прирост ROI:", -res_new.fun - (-res.fun))