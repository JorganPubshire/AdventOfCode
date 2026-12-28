import re

total = 0
do_flag = True

def mul(a, b):
    global do_flag
    global total
    if do_flag:
        total += a * b

def do():
    global do_flag
    do_flag = True

def dont():
    global do_flag
    do_flag = False

file = open ("../input/day3.in", "r")

for line in file:
    matches = re.findall("mul\(\d{1,3},\d{1,3}\)|do\(\)|don't\(\)", line)
    for match in matches:
        match = match.replace("\'","")
        eval(match)

print(total)