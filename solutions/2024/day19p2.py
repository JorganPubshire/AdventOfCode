from collections import defaultdict

file = open("../input/day19.in", "r")

towels = file.readline().strip().split(", ")
file.readline()
tests = list(map(lambda x: x.strip(), file.readlines()))
matches = 0
memo = defaultdict(int)

def check(test):
    if test in memo:
        return memo[test]
    else:
        combos = 0
        for towel in towels:
            if test.startswith(towel):
                val = check(test[len(towel):])
                if val:
                    combos += val
                    # print(f'{test} Found Combination: {towel} + {test[len(towel):]} = {val}')
        memo[test] = combos
    return memo[test]

towels.sort(key=lambda x: len(x))
for towel in towels:
    if len(towel) == 1:
        memo[towel] = 1
    else:
        memo[towel] = 1 + check(towel)

# print("******")

for test in tests:
    print(f'Testing: {test}')
    val = check(test)
    if val:
        # print(f'{val}: {test}')
        matches += val
    # else:
        # print(f'Impossible: {test}')

print(matches)