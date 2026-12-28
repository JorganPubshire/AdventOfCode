from collections import deque
file = open("../input/day24.in", "r")

registers = {}
operations = []

read_registers = True
for line in file:
    if line == "\n":
        read_registers = False
        continue
    if read_registers:
        parts = line.strip().split(": ")
        registers[parts[0]] = int(parts[1])
    else:
        parts = line.strip().split(" -> ")
        operation = parts[0].split(" ")
        operations.append((operation,parts[1]))

# print(registers)
# print(operations)

operations = deque(operations)
while operations:
    command = operations.popleft()
    reg1, op, reg2 = command[0]
    reg3 = command[1]
    if reg1 not in registers or reg2 not in registers:
        operations.append(command)
        continue
    reg_1_val = registers[reg1]
    reg_2_val = registers[reg2]
    reg_3_val = None
    if op == "AND":
        reg_3_val = reg_1_val & reg_2_val
    elif op == "OR":
        reg_3_val = reg_1_val | reg_2_val
    elif op == "XOR":
        reg_3_val = reg_1_val ^ reg_2_val
    registers[reg3] = reg_3_val

value = 0
for reg in sorted(registers.keys(), reverse=True):
    if reg.startswith("z"):
        value <<= 1
        value |= registers[reg]
    else: break
    print(f"{reg}: {registers[reg]}")
print(value)