import pandas as pd
from scipy.interpolate import interp1d
from scipy.optimize import minimize_scalar
import numpy as np

# System characteristics
total_stages = 3                # number of decision stages
initial_stock = 9               # starting amount of the resource
step = 1                        # discretisation interval
state_values = np.arange(0, initial_stock + step, step)   # grid of states

# cost_to_go[k, i] – minimal future cost at stage k for state state_values[i]
# optimal_control[k, i] – best decision at stage k for state state_values[i]
cost_to_go = np.zeros((total_stages + 1, len(state_values)))
optimal_control = np.zeros((total_stages + 1, len(state_values)))

# Immediate cost of applying decision y when in state x
def running_cost(y, x):
    return 2 * (y ** 2) + 5 * ((x - y) ** 2)

# Evolution of the system: next state after decision y from state x
def dynamics(y, x):
    return 0.6 * y + 0.4 * (x - y)

# Dynamic programming backward recursion
for k in range(1, total_stages + 1):
    if k > 1:
        cost_interpolator = interp1d(state_values, cost_to_go[k - 1],
                                     kind='linear', fill_value='extrapolate')

    for i, x in enumerate(state_values):
        if x == 0:
            cost_to_go[k][i] = 0.0
            optimal_control[k][i] = 0.0
            continue

        # Function to be minimised for a given state x
        def objective_func(y):
            immediate = running_cost(y, x)

            if k > 1:
                next_state_val = dynamics(y, x)
                immediate += cost_interpolator(next_state_val)

            return immediate

        # Bounded scalar optimisation: 0 <= y <= x
        result = minimize_scalar(objective_func, bounds=(0, x), method='bounded')

        optimal_control[k][i] = result.x
        cost_to_go[k][i] = result.fun

# Display the DP tables
print("Dynamic Programming Tables:")

for k in range(1, total_stages + 1):
    df = pd.DataFrame({
        'State X': state_values,
        f'Y* (k={k})': optimal_control[k],
        f'Cost (k={k})': cost_to_go[k]
    })
    
    print(f"\nStage k = {k} (steps left: {k})")
    print(df.round(4).to_string(index=False))

# Extract the optimal trajectory starting from initial_stock
print(f"\nOptimal path for initial stock = {initial_stock}")

current_state = initial_stock
path = []

for k in range(total_stages, 0, -1):
    # Continuous approximation of the optimal policy for stage k
    policy_interpolator = interp1d(state_values, optimal_control[k],
                                   kind='linear', fill_value='extrapolate')

    best_y = float(policy_interpolator(current_state))
    # Enforce the constraint 0 <= y <= x
    best_y = max(0.0, min(best_y, current_state))

    stage_cost_val = running_cost(best_y, current_state)
    next_state_val = dynamics(best_y, current_state)

    path.append({
        'Step': total_stages - k + 1,
        'DP Stage k': k,
        'Input X': current_state,
        'Optimal Y*': best_y,
        'Stage Cost': stage_cost_val,
        'Output X': next_state_val
    })

    current_state = next_state_val

trajectory_df = pd.DataFrame(path)

print(trajectory_df.round(4).to_string(index=False))

print("Total Minimum Cost:", cost_to_go[total_stages][-1])