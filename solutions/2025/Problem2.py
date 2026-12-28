from common.common import Solution
import re

class Problem2(Solution):
    def parse_input(self, input_data):
        output = (list(map(int, line.split("-"))) for line in input_data[0].split(","))
        return list(output)

    def part1(self, input_data):
        invalid_count = 0
        invalid_sum = 0
        dupe_pattern = r"^(\d+)\1$"
        for pair in input_data:
            for i in range(pair[0], pair[1] + 1):
                if re.match(dupe_pattern, str(i)):
                    invalid_count += 1
                    invalid_sum += i
        print(f"{invalid_count} invalid numbers")
        return invalid_sum

    def part2(self, input_data):
        invalid_count = 0
        invalid_sum = 0
        dupe_pattern = r"^(\d+)\1+$"
        for pair in input_data:
            for i in range(pair[0], pair[1] + 1):
                if re.match(dupe_pattern, str(i)):
                    invalid_count += 1
                    invalid_sum += i
        print(f"{invalid_count} invalid numbers")
        return invalid_sum

Problem2().solve()