from common.common import read_input
from collections import deque

def decompose_molecule(string):
    molecule = []
    running = ""
    for ch in string:
        if ch.isdigit():
            molecule.append(running)
            molecule.append(ch)
            running = ""
        elif ch.isupper():
            if running != "":
                molecule.append(running)
            running = ch
        else:
            running += ch
    molecule.append(running)
    return molecule

def parse_input(data):
    replacements = {}
    tests = []
    read_replacements = True
    for line in data:
        if line == "\n":
            read_replacements = False
            continue
        if read_replacements:
            parts = line.strip().split(" => ")
            if parts[0] not in replacements:
                replacements[parts[0]] = []
            replacements[parts[0]].append(parts[1])
        else:
            tests.append(decompose_molecule(line.strip()))
    return replacements, tests

def replace(molecule, index, new_value):
    new_molecule = molecule.copy()
    new_molecule.pop(index)
    for i in range(len(new_value)):
        new_molecule.insert(index + i, new_value[i])
    return new_molecule

def part1(replacements, tests):
    output = []
    for test in tests:
        results = set()
        for i,element in enumerate(test):
            if element in replacements:
                for replacement in replacements[element]:
                    results.add("".join(replace(test, i, replacement)))
        output.append(len(results))
        # print(f"{test}: {results}")
    return output

def part2(replacements, tests):
    output = []
    for test in tests:
        # print(f"Testing for {test}")
        queue = deque([(["e"], 0)])
        match_found = False
        while queue:
            molecule, transforms = queue.popleft()
            # print(f"Looking at {molecule} with {transforms} transforms")
            if molecule == test:
                output.append(transforms)
                match_found = True
                break
            for i, element in enumerate(molecule):
                if element in replacements:
                    for replacement in replacements[element]:
                        new_molecule = replace(molecule, i, replacement)
                        # print(f"Created {new_molecule} from {molecule} by replacing {molecule[i]} with {replacement}")
                        if len(new_molecule) <= len(test):
                            queue.append((new_molecule, transforms+1))
        if not match_found:
            output.append(-1)
    return output

data_mini = read_input(19, "mini")
data_in = read_input(19)

mini_replacements, mini_tests = parse_input(data_mini)
replacements, tests = parse_input(data_in)

print(f"Sample: {part1(mini_replacements, mini_tests)}")
print(f"Part 1: {part1(replacements, tests)}")
print(f"Sample 2: {part2(mini_replacements, mini_tests)}")
print(f"Part 2: {part2(replacements, tests)}")