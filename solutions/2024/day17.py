import re

file = open("../input/day17.in", "r")

def extract_nums(string):
    return list(map(int, re.findall(r'\d+',string)))

mem = {"A": extract_nums(file.readline())[0],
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

file.readline()
program = extract_nums(file.readline())

print(mem)
print(program)

instructions = [adv,bxl,bst,jnz,bxc,out,bdv,cdv]

idx = 0

while idx < len(program) - 1:
    instruction = instructions[program[idx]]
    operand = program[idx+1]
    value = instruction(operand)
    if value is not None:
        idx = value
    else:
        idx += 2

print(','.join(list(map(str,output))))