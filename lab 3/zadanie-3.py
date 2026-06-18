import numpy as np
import pandas as pd

# Setup: processing times on two stages
processing_stage1 = np.array([7, 1, 4, 6, 2, 9, 5])
processing_stage2 = np.array([3, 8, 5, 2, 7, 4, 6])
num_tasks = len(processing_stage1)

# Johnson algorithm for optimal two-machine flow shop scheduling
optimal_order_indices = [None] * num_tasks
left_idx, right_idx = 0, num_tasks - 1

is_scheduled = [False] * num_tasks

for _ in range(num_tasks):
    # Collect indices of unscheduled tasks
    unscheduled = [i for i in range(num_tasks) if not is_scheduled[i]]

    # Find the task with the smallest processing time (on either stage) among remaining tasks
    chosen_task = min(unscheduled, key=lambda i: min(processing_stage1[i], processing_stage2[i]))

    # Place the chosen task: if its stage1 time is smaller, fill from left; otherwise from right
    if processing_stage1[chosen_task] < processing_stage2[chosen_task]:
        optimal_order_indices[left_idx] = chosen_task
        left_idx += 1
    else:
        optimal_order_indices[right_idx] = chosen_task
        right_idx -= 1

    is_scheduled[chosen_task] = True

# Convert to 1‑based job numbers for output
optimal_order = [i + 1 for i in optimal_order_indices]
original_order = list(range(1, num_tasks + 1))

def compute_makespan_and_idle(job_sequence):
    """Return (total_idle_time, makespan) for a given 1‑based job sequence."""
    # Convert back to 0‑based indices
    seq_indices = [j - 1 for j in job_sequence]
    times1 = processing_stage1[seq_indices]
    times2 = processing_stage2[seq_indices]

    # Cumulative sums for the two stages
    cumsum1 = np.cumsum(times1)
    cumsum2 = np.cumsum(times2)

    # Cumulative idle time: max( sum_{i=1..k} A_i - sum_{i=1..k-1} B_i )
    cumsum2_shifted = np.insert(cumsum2[:-1], 0, 0)
    idle_per_position = cumsum1 - cumsum2_shifted
    total_idle = np.max(idle_per_position)

    # Total makespan = total stage2 time + total idle
    makespan = np.sum(times2) + total_idle
    return total_idle, makespan

idle_orig, makespan_orig = compute_makespan_and_idle(original_order)
idle_opt, makespan_opt = compute_makespan_and_idle(optimal_order)

print("Статистика пайплайна CI/CD")

print("Исходный порядок:", original_order)
print("Оптимальный порядок:", optimal_order)

results_df = pd.DataFrame({
    'Порядок': ['Исходный (1..7)', 'Алгоритм Джонсона'],
    'Суммарный простой I (мин)': [idle_orig, idle_opt],
    'Общее время Makespan (мин)': [makespan_orig, makespan_opt]
})

print(results_df.to_string(index=False))