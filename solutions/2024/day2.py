file = open("../input/day2.in", "r")

safe_sum = 0

for line in file:
    nums = line.strip().split(" ")
    print(nums)
    prev = int(nums[0])
    prev_inc = int(nums[1]) - int(nums[0]) > 0
    safe = True
    for i in range(1, len(nums)):
        diff = int(nums[i]) - prev
        inc = diff > 0
        prev = int(nums[i])
        print(f'Diff of {diff}, inc is {inc}')
        if diff == 0 or abs(diff) > 3 or inc != prev_inc:
            print("NOT SAFE")
            safe = False
            break
    if safe:
        print("SAFE")
        safe_sum += 1


def is_safe(arr):


print(safe_sum)
