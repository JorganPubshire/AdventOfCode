import sys
import time
file = open ("../input/day7.in", "r")

start = time.time()

values = []
def progress(current, max_val, start_time):
    elapsed = time.time() - start_time
    percent = current / max_val * 100
    minutes, seconds = divmod(elapsed, 60)
    sys.stdout.write('\r')
    sys.stdout.write("[%-20s] %.1f%% %d:%d" % ('='*int(percent/5), percent, minutes, seconds))
    sys.stdout.flush()

def compute(operands, operators):
    # print(f'Compute called with {operands} operands and {operators} operators')
    total = operands[0]
    for i in range(len(operators)):
        operator = operators[i]
        operand = operands[i+1]
        if operator == '0':
            total += operand
        elif operator == '1':
            total *= operand
        else:
            total = int(str(total)+str(operand))
    return total

def ternary(num):
    if num == 0:
        return '0'
    digits = []
    while num:
        num, r = divmod(num, 3)
        digits.append(str(r))
    return ''.join(reversed(digits))

def make_config(num, space):
    tern = ternary(num)
    pad = '0' * (space - len(tern))
    return list(pad+tern)

for line in file:
    nums = line.strip().split(" ")
    values.append([int(nums[0].replace(":","")),list(map(int, nums[1:]))])
# print(values)
file.close()

total = 0
count = 0
for value in values:
    count += 1
    # print(f'{count/len(values)*100:.1f}%')
    progress(count, len(values), start)
    target = value[0]
    nums = value[1]
    max_config = pow(3,len(nums)-1)
    # print(f'Target: {target}, nums: {nums}, max_config: {max_config}')
    match_found = False
    for i in range(max_config):
        config = make_config(i, len(nums)-1)
        if compute(nums, config) == target:
            match_found = True
            break
    if match_found:
        total += target
print()
print(total)