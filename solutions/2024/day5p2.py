from collections import deque

file = open ("../input/day5.in", "r")
rules = []
rules_dict = {}
updates = []
switch = False

def check_rules(rule_list, check):
    for rule in rule_list:
        try:
            if check.index(rule[1]) < check.index(rule[0]):
                return False
        except ValueError:
            pass
    return True

def reorder(rules_map, arr):
    queue = deque(arr)
    output = []
    while queue:
        item = queue.popleft()
        check_set = [x for x in arr if x not in output]
        deps = [x for x in check_set if x in rules_map.get(item, [])]
        if not deps:
            output.insert(0, item)
        else:
            queue.append(item)
    return output

for line in file:
    if line == "\n":
        switch = True
    elif not switch:
        rule = line.strip().split("|")
        rules.append(rule)
        if rule[0] in rules_dict:
            rules_dict[rule[0]].append(rule[1])
        else:
            rules_dict[rule[0]] = [rule[1]]
    else:
        updates.append(line.strip().split(","))
print(f'Processing {len(updates)} updates')

total = 0
count = 0
for update in updates:
    if not check_rules(rules, update):
        print(f'Inspecting {update}')
        arr = reorder(rules_dict, update)
        val = int(arr[int((len(arr)-1)/2)])
        print(f'Update #{count}: {update} failed, reordered to {arr}, adding {val} to total')
        total += val
    else:
        print(f'Update #{count}: {update} passed')
    count += 1

print(total)