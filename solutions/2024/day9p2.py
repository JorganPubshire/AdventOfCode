file = open("../input/day9.in", "r")
values = list(file.readline().strip())

disk = []
disk_idx = 0
blank_idx = []
file_idx = []
file_counter = 0
for i in range(len(values)):
    block_size = int(values[i])
    if i % 2 == 0:
        disk += [str(file_counter)] * block_size
        file_idx.append([disk_idx, block_size])
        file_counter += 1
    else:
        disk += ['.'] * block_size
        blank_idx.append([disk_idx, block_size])
    disk_idx += block_size
# print(''.join(disk))
# print(blank_idx)
# print(file_idx)

for file in reversed(file_idx):
    for blank in blank_idx:
        if blank[0] < file[0] and blank[1] >= file[1]:
            for i in range(blank[0], blank[0]+file[1]):
                disk[i] = str(file_idx.index(file))
            for i in range(file[0], file[0]+file[1]):
                disk[i] = '.'
            blank[0] = blank[0]+file[1]
            blank[1] = blank[1]-file[1]
            break
    # print(''.join(disk))

total = 0
for i in range(len(disk)):
    if disk[i] == '.':
        continue
    total += i * int(disk[i])
print(total)