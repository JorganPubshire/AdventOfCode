from itertools import product, permutations
import math

from common.common import Solution

class Adapter:
    value = None
    remaining_values = None
    children = None
    path_taken = None

    def __init__(self, values, path=[]):
        self.value = values[0]
        self.remaining_values = values[1:]
        # print(f"Creating adapter {self.value}")
        # self.path_taken = path.copy()
        # self.path_taken.append(self.value)
        self.create_children()

    def create_children(self):
        self.children = []
        for i in range(3):
            if i >= len(self.remaining_values):
                break
            if self.remaining_values[i] - self.value <= 3:
                self.children.append(Adapter(self.remaining_values[i:], self.path_taken))

    def count_leaves(self):
        if len(self.children) == 0:
            return 1
        else:
            count = 0
            for child in self.children:
                count += child.count_leaves()
            return count

class Problem10(Solution):
    def parse_input(self, input_data):
        return list(map(int, input_data))

    def part1(self, input_data):
        joltages = sorted(input_data)
        joltages.append(joltages[-1]+3)
        last_jolt, off_1, off_3 = 0, 0, 0
        for i, jolt in enumerate(joltages):
            if last_jolt == jolt - 1:
                off_1 += 1
            elif last_jolt == jolt - 3:
                off_3 += 1
            last_jolt = jolt
        return off_1 * off_3


    # def part2(self, input_data):
    #     joltages = sorted(input_data)
    #     joltages.insert(0,0)
    #     joltages.append(joltages[-1] + 3)
    #     diffs = []
    #     for i,jolt in enumerate(joltages):
    #         if i == len(joltages)-1:
    #             break




Problem10(2).solve()