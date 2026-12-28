from common.common import read_input

def str_val(string):
    return len(string) - len(eval(string))

def str_val_2(string):
    return 2 + string.count("\\") + string.count("\"")

def part1(data):
    total = 0
    for line in data:
        total += str_val(line.strip())
    return total

def part2(data):
    total = 0
    for line in data:
        total += str_val_2(line.strip())
    return total

data_in = read_input(8)
print(f"Part 1: {part1(data_in)}")
print(f"Part 2: {part2(data_in)}")