import math
from common.common import Solution

class Problem6(Solution):
    parse_count = 0

    def part1_parse(self, input_data):
        data = {}
        for line in input_data:
            for i, number in enumerate(line.split()):
                if i not in data:
                    data[i] = []
                data[i].append(number)
        return data

    def parse_input(self, input_data):
        if self.parse_count < 2:
            self.parse_count += 1
            return self.part1_parse(input_data)
        else:
            output_data = []
            for line in input_data:
                output_data.append([ch for ch in line])
            return output_data

    def compute(self, values, operator):
        if operator.strip() == "+":
            return sum(values)
        elif operator.strip() == "*":
            return math.prod(values)
        return None

    def part1(self, data):
        total = 0
        for key in data:
            total += self.compute(list(map(int, data[key][:-1])), data[key][-1])
        return total

    def part2(self, data):
        total = 0
        values = []
        operator = ""
        for j in range(len(data[0])):
            register = ""
            for i in range(len(data)):
                value = data[i][j]
                if i == len(data) - 1:
                    operator += value
                else:
                    register += value
            if register.strip() == "":
                total += self.compute(values, operator)
                values = []
                operator = ""
            else:
                values.append(int(register))
        total += self.compute(values, operator)
        return total



Problem6().solve()