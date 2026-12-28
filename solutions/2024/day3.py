import re

def mul(a, b):
    return a * b

file = open ("../input/day3.in", "r")

total = 0

for line in file:
    matches = re.findall("mul\(\d{1,3},\d{1,3}\)", line)
    print(matches)
    for match in matches:
        total += eval(match)
        print(total)