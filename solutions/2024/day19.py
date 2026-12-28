from collections import deque

file = open("../input/day19mini.in", "r")

towels = file.readline().strip().split(", ")
file.readline()
tests = list(map(lambda x: x.strip(), file.readlines()))
matches = 0
memo = {}

def check(test):
    # print(f'Testing {test}')
    if test in memo:
        return memo[test]
    if test in towels:
        memo[test] = True
    else:
        test_vals = []
        for towel in towels:
            if test.startswith(towel):
                test_vals.append(check(test[len(towel):]))
        memo[test] = any(test_vals)
    return memo[test]

for towel in towels:
    memo[towel] = True

for test in tests:
    if check(test):
        print(test)
        matches += 1

print(matches)