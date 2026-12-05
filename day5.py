'''Day 5 solution, Python

Jessie Thwaites, Dec 2026
'''

import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--test', action='store_true', default=False,
                    help='run on test input')
args = parser.parse_args()

if args.test:
    file = 'inputs/test5_input.txt'
else:
    file = 'inputs/day5_input.txt'

with open(file, 'r') as f:
    lines = f.readlines()[0].rstrip('\n')

def mult(a,b):
    return a*b
def div(a,b):
    return int(a/b)
def octal(a,b):
    b = int(format(a, 'o'))
    return b
def bksp(a,b):
    if a==0:
        return 0
    a=str(a)[:-1]
    if a:
        return int(a)
    else:
        return 0
def swap(a, b):
    a = str(a)
    return int(a.replace(str(b[0]), str(b[1])))
def add(a,b):
    v = int('{}{}'.format(a, b))
    return v

def get_operator(a):
    if '*' in a:
        return (mult, int(a.replace('*','').replace(']', '')))
    if '/' in a:
        return (div, int(a.replace('/','').replace(']','')))
    if '->' in a:
        a = a.split('->')
        return (swap, (int(a[0]), int(a[-1].replace(']',''))))
    if 'oct' in a:
        return (octal, None)
    if 'bksp' in a:
        return (bksp, None)
    else:
        return (add, int(a.replace(']','')))

lines = lines.split('[')[1:]
directions = list(map(get_operator, lines))

# keep track of numbers reached
nums = []
for (op, d1) in directions:
    current1=0
    current1 = op(current1, d1)
    if current1 not in nums: 
        nums.append(current1)
    for (op, d2) in directions:
        current2 = op(current1, d2)
        if current2 not in nums:
            nums.append(current2)
        for (op, d3) in directions:
            current3 = op(current2, d3)
            if current3 not in nums:
                nums.append(current3)

print('Part 1: ', sum(nums))

def is_valid(a):
    # max 4 digits on screen
    if a < 10000:
        return True
    else:
        return False
# the ones that could cause it to become
# invalid are add, mult, oct
def get_valid(a):
    if ('/' in a) or ('->' in a) or ('bksp' in a):
        return False
    else:
        return True

validation_msk = list(map(get_valid,lines))
nums = []
all_valid=True

