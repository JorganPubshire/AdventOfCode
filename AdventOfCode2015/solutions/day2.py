from common.common import *

def get_surface_area(l, w, h):
    return (2*l*w) + (2*w*h) + (2*h*l) + min(l*w,w*h,h*l)

def get_bow_length(l, w, h):
    return min((2*l)+(2*w),(2*w)+(2*h),(2*h)+(2*l)) + (l*w*h)

def part1(lines):
    total = 0
    for line in lines:
        total += get_surface_area(*list(map(int, line.split("x"))))
    return total

def part2(lines):
    total = 0
    for line in lines:
        total += get_bow_length(*list(map(int, line.split("x"))))
    return total

data = read_input(2)
print(f"Part 1: {part1(data)}")
print(f"Part 2: {part2(data)}")