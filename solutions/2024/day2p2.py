file = open("../input/day2.in", "r")

def is_safe(nums):
    prev = int(nums[0])
    prev_inc = int(nums[1]) - int(nums[0]) > 0
    for i in range(1, len(nums)):
        diff = int(nums[i]) - prev
        inc = diff > 0
        prev = int(nums[i])
        print(f'Diff of {diff}, inc is {inc}')
        if diff == 0 or abs(diff) > 3 or inc != prev_inc:
            return False
    return True

safe_sum = 0

for line in file:
    nums = list(map(int,line.strip().split(" ")))
    print(nums)

    if is_safe(nums):
        print("SAFE")
        safe_sum += 1
    else:
        for i in range(0, len(nums)):
            if is_safe([x for n,x in enumerate(nums) if n!=i]):
                safe_sum += 1
                break

print(safe_sum)