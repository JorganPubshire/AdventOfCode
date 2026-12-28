import re
import time
import sys

file = open("../input/day17.in", "r")

def progress(current, max_val, start_time):
    elapsed = time.time() - start_time
    percent = current / max_val * 100
    minutes, seconds = divmod(elapsed, 60)
    sys.stdout.write('\r')
    sys.stdout.write("[%-20s] %.1f%% %d:%d" % ('='*int(percent/5), percent, minutes, seconds))
    sys.stdout.flush()

def extract_nums(string):
    return list(map(int, re.findall(r'\d+',string)))

mem = {
        "A": extract_nums(file.readline())[0],
        "B": extract_nums(file.readline())[0],
        "C": extract_nums(file.readline())[0]}
output = []

def get_combo_val(operand):
    value = operand
    if operand == 4:
        value = mem["A"]
    elif operand == 5:
        value = mem["B"]
    elif operand == 6:
        value = mem["C"]
    return value

def adv(operand):
    mem["A"] = mem["A"] // pow(2, get_combo_val(operand))
    return None

def bxl(operand):
    mem["B"] = mem["B"] ^ operand
    return None

def bst(operand):
    mem["B"] = get_combo_val(operand) % 8
    return None

def jnz(operand):
    if mem["A"] != 0:
        return operand
    return None

def bxc(operand):
    mem["B"] = mem["B"] ^ mem["C"]
    return None

def out(operand):
    output.append(get_combo_val(operand) % 8)
    return None

def bdv(operand):
    mem["B"] = mem["A"] // pow(2, get_combo_val(operand))
    return None

def cdv(operand):
    mem["C"] = mem["A"] // pow(2, get_combo_val(operand))
    return None

instructions = [adv,bxl,bst,jnz,bxc,out,bdv,cdv]

file.readline()
prog = extract_nums(file.readline())

print(mem)
print(prog)

def evaluate(program):
    idx = 0
    while idx < len(program) - 1:
        instruction = instructions[program[idx]]
        operand = program[idx+1]
        value = instruction(operand)
        # if instruction == 5:
        #     if output[-1] != program[len(output)-1]:
        #         break
        if value is not None:
            idx = value
        else:
            idx += 2

start_time = time.time()
min_val = pow(8, len(prog)-1)
max_val = pow(8, len(prog))
gap = max_val - min_val
print(f'Checking values between {min_val} and {max_val}: {max_val-min_val} possible options')
for i in range(int(min_val+(gap*(3/4))), max_val):
    mem["A"] = min_val + i
    mem["B"] = 0
    mem["C"] = 0
    output = []
    evaluate(prog)
    if output == prog:
        print()
        print(i)
        break
    else:
        print(f"{output} != {prog}")

print(','.join(list(map(str,output))))