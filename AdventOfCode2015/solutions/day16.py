from common.common import read_input
import re

def part1(target, options):
    results = []
    for i in options:
        option = options[i]
        valid_match = True
        for key in target:
            if key in option:
                valid_match = valid_match and target[key] == option[key]
        for key in option:
            if key not in target:
                valid_match = False
        if valid_match:
            results.append(i)
    return results

def part2(target, options):
    results = []
    for i in options:
        option = options[i]
        valid_match = True
        for key in target:
            if key in option:
                if key in ["cats", "trees"]:
                    valid_match = valid_match and target[key] < option[key]
                elif key in ["pomeranians", "goldfish"]:
                    valid_match = valid_match and target[key] > option[key]
                else:
                    valid_match = valid_match and target[key] == option[key]
        for key in option:
            if key not in target:
                valid_match = False
        if valid_match:
            results.append(i)
    return results

def mapify(line):
    match = re.findall("[a-z]+: \d+", line.strip())
    out_map = {}
    for item in match:
        parts = item.split(": ")
        out_map[parts[0]] = int(parts[1])
    return out_map

data_memory = read_input(16,"memory")
data_in = read_input(16)
memory = {}
ticker = mapify(data_in[0])
for i,line in enumerate(data_memory):
     memory[i+1] = mapify(line)

print(f"Part 1: {part1(ticker, memory)}")
print(f"Part 2: {part2(ticker, memory)}")
