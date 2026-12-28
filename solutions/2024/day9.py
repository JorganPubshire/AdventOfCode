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
        file_idx += range(disk_idx, disk_idx+block_size)
        file_counter += 1
    else:
        disk += ['.'] * block_size
        blank_idx += range(disk_idx, disk_idx+block_size)
    disk_idx += block_size
# print(''.join(disk))
# print(blank_idx)
# print(file_idx)


moved_count = 0
for i in range(len(disk)):
    # print(f'Inspecting index {i}: {disk[i]}')
    if disk[i] == '.':
        right = file_idx[len(file_idx)-1-moved_count]
        if i >= right:
            # print("All files have been moved.")
            break
        # print(f'Swapping values {i}: {disk[i]} and {right}: {disk[right]}')
        disk[i] = disk[right]
        disk[right] = '.'
        moved_count += 1
# print(disk)
total = 0
for i in range(len(disk)):
    if disk[i] == '.':
        break
    total += i * int(disk[i])
print(total)