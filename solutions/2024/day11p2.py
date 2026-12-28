import time
import sys
from functools import cache

file = open("../input/day11.in", "r")
line = file.readline().strip()
file.close()
nums = list(map(int, line.split(" ")))
print(nums)

memo={}

def blink(num):
    str_num = str(num)
    if num == 0:
        return [1]
    elif len(str_num) % 2 == 0:
        mid = len(str_num) // 2
        return [int(str_num[:mid]),int(str_num[mid:])]
    else:
        return [num*2024]

def count(stones, blinks):
    # print(f'Counting {stones} after {blinks} blinks')
    if blinks == 0:
        return len(stones)

    total = 0
    for stone in stones:
        key = (stone, blinks)
        if key in memo:
            total += memo[key]
        else:
            new_stones = blink(stone)
            memo[key] = count(new_stones, blinks-1)
            total += memo[key]
    return total

print(count(nums, 75))