from common.common import *
import hashlib

def part1(data):
    target = "00000"
    salt = 0
    while True:
        salt += 1
        if hashlib.md5((data+str(salt)).encode()).hexdigest().startswith(target):
            return salt

def part2(data):
    target = "000000"
    salt = 0
    while True:
        salt += 1
        if hashlib.md5((data + str(salt)).encode()).hexdigest().startswith(target):
            return salt

data = read_input(4)[0]
print(f"Part 1: {part1(data)}")
print(f"Part 2: {part2(data)}")