file = open ("../input/day7.in", "r")

values = []

for line in file:
    nums = line.strip().split(" ")
    values.append([int(nums[0].replace(":","")),list(map(int, nums[1:]))])
# print(values)
file.close()

total = 0
for value in values:
    target = value[0]
    nums = value[1]
    max_config = pow(2,len(nums)-1)
    # print(f'Target: {target}, nums: {nums}, max_config: {max_config}')
    match_found = False
    for i in range(max_config):
        running_total = nums[0]
        config = list(format(i, "0"+str(len(nums)-1)+"b"))
        for idx in range(len(config)):
            if config[idx] == '0':
                running_total += nums[idx+1]
            else:
                running_total *= nums[idx+1]
        if running_total == target:
            match_found = True
            break
    if match_found:
        total += target
print(total)