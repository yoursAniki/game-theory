import pandas as pd
import numpy as np

# System parameters
num_seasons = 4          # number of stages/seasons (N)
max_age = 6              # maximum useful age (T_max)
initial_age = 1          # starting age of the asset (t0)

# Context mapping: revenue(t) = performance when keeping asset of age t,
# replacement_cost(t) = cost to replace an asset of age t
def revenue(age):
    return 32 - 4 * age if age <= max_age else 0

def replacement_cost(age):
    return 3 + 3 * age

# DP table dimensions: we need states up to max(initial_age + num_seasons, max_age+1)
max_state_age = max(max_age + 2, initial_age + num_seasons + 1)
# max_profit[k][t] = maximum total profit with k seasons remaining and asset age t
max_profit = np.full((num_seasons + 1, max_state_age), -np.inf)
# best_action[k][t] = 0 (keep) or 1 (replace)
best_action = np.zeros((num_seasons + 1, max_state_age), dtype=int)

# Base case: k = 1 (last season)
for age in range(max_state_age):
    keep_profit = revenue(age)
    replace_profit = revenue(0) - replacement_cost(age)

    if keep_profit >= replace_profit: # keep if equal
        max_profit[1][age] = keep_profit
        best_action[1][age] = 0 # Keep
    else:
        max_profit[1][age] = replace_profit
        best_action[1][age] = 1 # Replace

# Recursive step: k = 2..num_seasons
for remaining in range(2, num_seasons + 1):
    for age in range(max_state_age - 1): # avoid index out of bounds for age+1
        keep_profit = revenue(age) + max_profit[remaining - 1][age + 1]
        replace_profit = (revenue(0) - replacement_cost(age)
                          + max_profit[remaining - 1][1])

        if keep_profit >= replace_profit:
            max_profit[remaining][age] = keep_profit
            best_action[remaining][age] = 0   # Keep
        else:
            max_profit[remaining][age] = replace_profit
            best_action[remaining][age] = 1   # Replace

# Backward pass: reconstruct optimal trajectory
current_age = initial_age
policy_path = []

for remaining in range(num_seasons, 0, -1):
    action = best_action[remaining][current_age]

    if action == 1:
        action_name = "Заменить"
        stage_profit = revenue(0) - replacement_cost(current_age)
        next_age = 1 # age resets to 1 after replacement
    else:
        action_name = "Продолжить"
        stage_profit = revenue(current_age)
        next_age = current_age + 1

    policy_path.append({
        'Сезон': num_seasons - remaining + 1,
        'Осталось этапов (k)': remaining,
        'Возраст на старте (t)': current_age,
        'Оптимальное действие': action_name,
        'Прибыль за этап': stage_profit
    })

    current_age = next_age

print(f"Оптимальная политика (t0 = {initial_age})")

policy_df = pd.DataFrame(policy_path)
print(policy_df.to_string(index=False))

print(f"\nМаксимальная суммарная прибыль за {num_seasons} сезона: "
      f"{max_profit[num_seasons][initial_age]:.0f} у.е.")