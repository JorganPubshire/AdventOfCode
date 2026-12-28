file = open("../input/day11.in", "r")
line = file.readline().strip()
file.close()
nums = list(map(int, line.split(" ")))
print(nums)

for iteration in range(25):
    new_nums = []
    for i in range(len(nums)):
        num = nums[i]
        str_num = str(num)
        if num == 0:
            new_nums.append(1)
        elif len(str_num) % 2 == 0:
            left = str_num[:len(str_num) // 2]
            right = str_num[len(str_num) // 2:]
            # print(f'Split {num} to {left} and {right}')
            new_nums.append(int(left))
            new_nums.append(int(right))
        else:
            new_nums.append(num*2024)
    nums = new_nums
    # print(nums)
# print(nums)
print(len(nums))