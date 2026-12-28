from sympy import symbols, Eq, solve
import re

totals_offset = 10000000000000

def extract_nums(string, offset=0):
    nums = list(map(int, re.findall(r'\d+',string)))
    if offset > 0:
        for i in range(len(nums)):
            nums[i] = nums[i] + offset
    return nums

file = open("../input/day13.in", "r")
lines = file.readlines()
tokens = 0
for i in range(len(lines)):
    if i % 4 == 0:
        button_a = extract_nums(lines[i])
        button_b = extract_nums(lines[i + 1])
        totals = extract_nums(lines[i + 2], totals_offset)
        print(f'{button_a} {button_b} {totals}')
        a,b = symbols('a b', integer=True)
        eq_a = Eq((a * button_a[0]) + (b * button_b[0]), totals[0])
        eq_b = Eq((a * button_a[1]) + (b * button_b[1]), totals[1])
        sol = solve([eq_a, eq_b], (a,b))
        # print(sol)
        if sol:
            tokens += sol[a] * 3 + sol[b]
print(tokens)