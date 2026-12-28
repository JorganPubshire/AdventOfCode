from common.common import Solution
import re

class Problem2(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append(Password.from_string(line))
        return output

    def part1(self, input_data):
        return self.count_valid_passwords(input_data)[0]

    def part2(self, input_data):
        return self.count_valid_passwords(input_data)[1]

    @staticmethod
    def count_valid_passwords(passwords):
        count_count = 0
        position_count = 0
        for password in passwords:
            if password.validate_count():
                count_count += 1
            if password.validate_positions():
                position_count += 1
        return count_count, position_count


class Password:
    min_num = None
    max_num = None
    check_char = None
    password = None

    def __init__(self, minN, maxN, check, passwd):
        self.min_num = int(minN)
        self.max_num = int(maxN)
        self.check_char = check
        self.password = passwd

    def validate_count(self):
        pattern = r"(" + re.escape(f"{self.check_char}") + r")"
        matches = re.findall(pattern, self.password)
        if matches:
            return self.min_num <= len(matches) <= self.max_num
        else:
            return False

    def validate_positions(self):
        a = self.password[self.min_num-1] == self.check_char
        b = self.password[self.max_num - 1] == self.check_char
        return (a and not b) or (b and not a)

    @staticmethod
    def from_string(input):
        pattern = r"^(\d+)-(\d+) (\w): (\w+)$"
        m = re.search(pattern, input)
        if m:
            return Password(*m.groups())

Problem2().solve()