'''Day 2 solution, Python

Jessie Thwaites, Dec 2026
'''

import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--test', action='store_true', default=False,
                    help='run on test input')
args = parser.parse_args()

if args.test:
    inputs = 'roygbvroygbvroygbv' #'vrvbvg' #'rybryb' #'roygbv' # 'vbgyor'
else:
    file = 'inputs/day2_input.txt'

    with open(file, 'r') as f:
        inputs = f.readlines()[0].rstrip('\n')

# key of locations as integers
loc = {
        'r':0,
        'o':1,
        'y':2,
        'g':3,
        'b':4,
        'v':5,
    }

def get_location(inputs):
    current = 0 #start on r
    steps = 0
    for i in inputs:
        if loc[i] <= current:
            steps += (6-current) + loc[i]
        else:
            steps+= loc[i] - current
        current = loc[i]
    return steps

print('Part 1: ', get_location(inputs))

# Part 2: know the sorted string will always be 
# max (highest number of 6s). In order: rvbgyo
# this is just the location reversed, but with r=6
loc['r'] = 6
rearranged_input = sorted(inputs, key=lambda v: loc[v], reverse=True)

# change it back to real location
loc['r'] = 0
print('Part 2: ', get_location(rearranged_input))

