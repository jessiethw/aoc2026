'''Day 1 solution, Python

Jessie Thwaites, Dec 2026
'''

import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--test', action='store_true', default=False,
                    help='run on test input')
args = parser.parse_args()

if args.test:
    file = 'inputs/test1_input.txt'
else:
    file = 'inputs/day1_input.txt'

with open(file, 'r') as f:
    lines = f.readlines()

inputs = np.array([int(l.rstrip('\n')) for l in lines])

# np.unique would make this trivial. do it manually instead
def get_unique(inputs):
    inputs.sort()
    msk = np.concatenate([[True], inputs[:-1] != inputs[1:]]) #skips the first value
    unique = inputs[msk]
    return unique, [np.count_nonzero(inputs==u) for u in unique]

unique, n_uniq = get_unique(inputs)
top_three = sorted(zip(n_uniq, unique))[-3:]
print('Part 1: ', top_three[0][1]*top_three[1][1]*top_three[2][1])

bottom_three = sorted(zip(n_uniq, unique))[:3]
print('Part 2: ', bottom_three[0][1]*bottom_three[1][1]*bottom_three[2][1])


