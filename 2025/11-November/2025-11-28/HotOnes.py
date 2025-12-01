# Fiddler on the Proof 11-28-2025
import math

MAX_NUM = 100

def get_min_sauces(max_num):
    return math.ceil(math.log2(max_num))

# this equals 7 for MAX_NUM = 100
min_sauces = get_min_sauces(MAX_NUM)

# looping structure to solve the problem
n_valid_combos = 0
sauces = list(range(min_sauces + 1))

# first two sauces MUST be 1 and 2
sauces[0] = 1
sauces[1] = 2
# third sauce MUST be 3 or 4
for i3 in range(3,5):
    sauces[2] = i3
    i4_range_max = sum(sauces[:3]) + 2
    for i4 in range(i3+1, i4_range_max):
        sauces[3] = i4
        i5_range_max = sum(sauces[:4]) + 2
        for i5 in range(i4+1, i5_range_max):
            sauces[4] = i5
            i6_range_max = sum(sauces[:5]) + 2
            for i6 in range(i5+1, i6_range_max):
                sauces[5] = i6
                i7_range_max = min(sum(sauces[:6]) + 2, MAX_NUM + 1)
                for i7 in range(i6+1, i7_range_max):
                    sauces[6] = i7
                    # looping method ensures all numbers from 1 to sum(sauces) can be formed
                    if sum(sauces) >= MAX_NUM:
                        n_valid_combos += 1

print(f"Number of valid sauce combinations to make all {MAX_NUM} sauces with {min_sauces} base sauces: {n_valid_combos}")

# Test for the 1-10 with 4 sauces case
n_valid_combos_10 = 0
sauces_10 = list(range(5))
sauces_10[0] = 1
sauces_10[1] = 2
for i3 in range(3,5):
    sauces_10[2] = i3
    i4_range_max = sum(sauces_10[:3]) + 2
    for i4 in range(i3+1, i4_range_max):
        sauces_10[3] = i4
        if sum(sauces_10) >= 10:
            n_valid_combos_10 += 1
print(f"Number of valid sauce combinations to make all 10 sauces with 4 base sauces: {n_valid_combos_10}")