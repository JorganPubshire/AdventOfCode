from common.common import read_input

def get_container_combo(num, length):
    return list(format(num, 'b').zfill(length))


def part1(containers, target):
    valid_combos = []
    for i in range(2**len(containers)):
        combo = get_container_combo(i, len(containers))
        sum = 0
        for j in range(len(combo)):
            if combo[j] == "1":
                sum += containers[j]
            if sum > target:
                break
        if sum == target:
            valid_combos.append(combo)
    return len(valid_combos)

def part2(containers, target):
    valid_combos = []
    for i in range(2 ** len(containers)):
        combo = get_container_combo(i, len(containers))
        sum = 0
        for j in range(len(combo)):
            if combo[j] == "1":
                sum += containers[j]
            if sum > target:
                break
        if sum == target:
            valid_combos.append(combo)
    min_len = valid_combos[0].count("1")
    count = 0
    for combo in valid_combos:
        if combo.count("1") < min_len:
            min_len = combo.count("1")
            count = 1
        elif combo.count("1") == min_len:
            count += 1
    return count

data_in = read_input(17)
containers = []
for line in data_in:
    containers.append(int(line))

print(f"Part 1: {part1(containers, 150)}")
print(f"Part 2: {part2(containers, 150)}")