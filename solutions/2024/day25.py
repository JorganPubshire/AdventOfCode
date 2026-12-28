file = open("../input/day25.in", "r")

locks = []
keys = []

current = []
for line in file:
    # print(line.strip())
    if line == "\n":
        counts = []
        for j in range(len(current[0])):
            count = -1
            for i in range(len(current)):
                if current[i][j] == "#":
                    count += 1
            counts.append(count)
        if current[0][0] == ".":
            keys.append(tuple(counts))
        else:
            locks.append(tuple(counts))
        current = []
    else:
        current.append(list(line.strip()))
counts = []
for j in range(len(current[0])):
    count = -1
    for i in range(len(current)):
        if current[i][j] == "#":
            count += 1
    counts.append(count)
if current[0][0] == ".":
    keys.append(tuple(counts))
else:
    locks.append(tuple(counts))

# print(keys)
# print(locks)

count = 0
for lock in locks:
    for key in keys:
        key_match = True
        for i in range(len(lock)):
            if key[i] > 5 - lock[i]:
                key_match = False
                break
        if key_match:
            count += 1
            # print(f"Lock {lock} and key {key} are compatible!")
print(count)