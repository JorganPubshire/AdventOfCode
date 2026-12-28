from common.common import *

def part1(string):
    ups = string.count("(")
    downs = string.count(")")
    return ups - downs

def part2(string):
    floor = 0
    pos = -1
    while floor != -1:
        pos += 1
        if string[pos] == "(":
            floor += 1
        else:
            floor -= 1
    return pos+1

data = read_input(1)
print(f"Part 1: {part1(data[0])}")
print(f"Part 2: {part2(data[0])}")