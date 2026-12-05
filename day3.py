'''Day 3 solution, Python

Jessie Thwaites, Dec 2026
'''

import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--test', action='store_true', default=False,
                    help='run on test input')
args = parser.parse_args()

if args.test:
    file = 'inputs/test3_input.txt'
else:
    file = 'inputs/day3_input.txt'

with open(file, 'r') as f:
    lines = f.readlines()

# find the trees
trees = []
for i, l in enumerate(lines):
    start = 0
    while start<len(l):
        t = l.find('#', start)
        if t != -1:
            trees.append((i,t))
        else:
            break
        start = t+1

# check for squares
squares = 0
# skip last row in first loop
msk = np.array([t[0] < len(lines[0])-2 for t in trees])
for first in range(np.count_nonzero(msk)):
    for second in range(len(trees)):
        t1 = trees[first]
        t2 = trees[second]
        # get the other two corners
        t3 = (t2[1]+t1[0]-t1[1], t1[1])
        t4 = (t2[1]+t1[0]-t1[1], t2[1])
        if t1 == t2:
            # skip identical ones
            continue
        # enforce t2 > t1:
        if t2[1] < t1[1] or t2[0] < t1[0]:
            continue
        if t1[0] != t2[0]: 
            # not on the same row
            break
        if (t3 in trees) and (t4 in trees):
            #found a square!
            squares += 1
            #print(t1, t2, ' = True!')

print('Part 1 ', squares)
