import numpy as np
import re

def extract_nums(string):
    return list(map(int, re.findall(r'\d+',string)))

file = open("../input/day13.in", "r")
lines = file.readlines()
cases = []
for a_press in range(len(lines)):
    if a_press % 4 == 0:
        a = extract_nums(lines[a_press])
        b = extract_nums(lines[a_press + 1])
        totals = extract_nums(lines[a_press + 2])
        # print(f'{a} {b} {totals}')
        cases.append((a, b, totals))

tokens = 0
for case in cases:
    print(case)
    button_a = case[0]
    button_b = case[1]
    totals = case[2]
    solutions = []
    for a_press in range(1, 100):
        x_val_a = button_a[0] * a_press
        y_val_a = button_a[1] * a_press
        for b_press in range(1, 100):
            x_val_b = button_b[0] * b_press
            y_val_b = button_b[1] * b_press
            if x_val_a + x_val_b == totals[0] and y_val_a + y_val_b == totals[1]:
                solutions.append((a_press,b_press))
            elif x_val_a + x_val_b > totals[0] or y_val_a + y_val_b > totals[1]:
                break
    min_cost = 0
    for solution in solutions:
        cost = solution[0]*3 + solution[1]
        if cost < min_cost or min_cost == 0:
            min_cost = cost
    tokens += min_cost

print(tokens)