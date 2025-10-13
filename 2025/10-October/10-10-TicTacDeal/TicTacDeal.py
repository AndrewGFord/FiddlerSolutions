# Initial setup that applies to both problems

import numpy as np

probabilities = np.array([2, 3, 4, 5, 6, 5, 4, 3, 2]).reshape([3,3])/36
n_rows = 3
n_cols = 3

# Answer to first problem
# probability of each winning combination- ignoring order of rolls for now
total_prob = 0
for row_idx in range(n_rows):
    total_prob += probabilities[row_idx, :].prod()
for col_idx in range(n_cols):
    total_prob += probabilities[:, col_idx].prod()
for diag in [probabilities.diagonal(), np.fliplr(probabilities).diagonal()]:
    total_prob += diag.prod()
total_prob *= 6 # accounts for 3! ways to order the rolls per winning combination
print(f"Probability of winning with 3 rolls: {total_prob}")

# Did the same calculation manually to verify
#manual_calculation = (2*3*4 + 5*6*5 + 4*3*2 + 2*5*4 + 3*6*3 + 4*5*2 + 2*6*2 + 4*6*4) / (6**5)
#print(manual_calculation)

# Answer to second problem
def check_for_win(grid):
    for row_idx in range(n_rows):
        if np.all(grid[row_idx, :] == 1):
            return True
    for col_idx in range(n_cols):
        if np.all(grid[:, col_idx] == 1):
            return True
    for diag in [grid.diagonal(), np.fliplr(grid).diagonal()]:
        if np.all(diag == 1):
            return True
    return False

def get_roll_sequence(idx, n_options, n_rolls):
    roll_sequence = []
    for i in range(n_rolls):
        roll_sequence.append(idx % n_options)
        idx //= n_options
    return roll_sequence

n_options = 10 # add one option for all possible rolls outside of 3-11 range (probability 2/36)
n_rolls = 5 # double-checked that results match when this equals 3
n_sequences = n_options**n_rolls
total_prob = 0
prob_no_grid = 1 - np.sum(probabilities)
for seq_idx in range(n_sequences):
    roll_sequence = get_roll_sequence(seq_idx, n_options, n_rolls)
    grid = np.zeros([3,3])
    prob = 1
    for roll in roll_sequence:
        if roll < 9:
            row_idx = roll // 3
            col_idx = roll % 3
            prob *= probabilities[row_idx, col_idx]
            grid[row_idx, col_idx] = 1
        else:
            prob *= prob_no_grid
    if check_for_win(grid):
        total_prob += prob

print(f"Probability of winning with {n_rolls} rolls: {total_prob}")