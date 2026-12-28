file = open ("../input/day5.in", "r")
rules = []
updates = []
switch = False

for line in file:
    if line == "\n":
        switch = True
    elif not switch:
        rules.append(line.strip().split("|"))
    else:
        updates.append(line.strip().split(","))
print(rules)
print(updates)

total = 0
for update in updates:
    passes = True
    for rule in rules:
        try:
            if update.index(rule[1]) < update.index(rule[0]):
                passes = False
                break
        except ValueError:
            pass
    if passes:
        val = int(update[int((len(update)-1)/2)])
        print(f'Update {update} passed, adding {val} to total')
        total += val

print(total)