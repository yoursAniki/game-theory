import pandas as pd
from scipy.interpolate import interp1d
import numpy as np

# System parameters
initial_resource = 18
num_periods = 3
state_grid = np.array([0, 3, 6, 9, 12, 15, 18])
control_step = 3
carryover_A = 0.5
carryover_B = 0.5

def revenue_A(invest_A):
    return 7 * invest_A + 0.12 * invest_A**2

def revenue_B(invest_B):
    return 4 * invest_B + 0.16 * invest_B**2

# DP Tables initialization
value_table = np.zeros((num_periods + 1, len(state_grid)))
optimal_control = np.zeros((num_periods + 1, len(state_grid)))

# Forward DP algorithm
for period in range(1, num_periods + 1):
    if period > 1:
        # Interpolator for continuous future value function
        prev_value_interp = interp1d(
            state_grid, value_table[period - 1],
            kind='linear', fill_value='extrapolate'
        )

    for state_idx, state in enumerate(state_grid):
        best_value = -np.inf
        best_control = -1

        # Iterate over discrete control values
        for control in range(0, int(state) + 1, control_step):
            invest_B = state - control
            immediate_reward = revenue_A(control) + revenue_B(invest_B)

            if period == 1:
                current_value = immediate_reward
            else:
                next_state = carryover_A * control + carryover_B * invest_B
                current_value = immediate_reward + float(prev_value_interp(next_state))

            if current_value > best_value:
                best_value = current_value
                best_control = control

        value_table[period][state_idx] = best_value

        optimal_control[period][state_idx] = best_control

print("Dynamic Programming Tables")

for period in range(1, num_periods + 1):
    print(f"\nRemaining periods: k = {period}")

    df = pd.DataFrame({
        'State X': state_grid,
        'Optimal Y*': optimal_control[period],
        'Max Value F': value_table[period].round(2)
    })

    print(df.to_string(index=False))

print("\nOptimal trajectory for initial resource = 18")

current_state = initial_resource

trajectory = []

for period in range(num_periods, 0, -1):
    control_interp = interp1d(
        state_grid, optimal_control[period],
        kind='linear', fill_value='extrapolate'
    )
    optimal_control_val = float(control_interp(current_state))

    period_reward = revenue_A(optimal_control_val) + revenue_B(current_state - optimal_control_val)

    next_state = carryover_A * optimal_control_val + carryover_B * (current_state - optimal_control_val)

    trajectory.append({
        'Period': num_periods - period + 1,
        'Incoming Resource (X)': round(current_state, 2),
        'Invest in A (Y*)': round(optimal_control_val, 2),
        'Invest in B (X-Y*)': round(current_state - optimal_control_val, 2),
        'Period Reward': round(period_reward, 2)
    })

    current_state = next_state

trajectory_df = pd.DataFrame(trajectory)

print(trajectory_df.to_string(index=False))

print(f"\nActual total reward: {trajectory_df['Period Reward'].sum():.2f}")