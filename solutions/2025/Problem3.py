from common.common import Solution

class Problem3(Solution):
    def parse_input(self, input):
        output = []
        for line in input:
            output.append(list(map(int, list(line))))
        return output

    def first_max_with_index(self, bank):
        max_value = 0
        max_index = 0
        for index, value in enumerate(bank):
            if value > max_value:
                max_value = value
                max_index = index
        return max_value, max_index

    def larget_possible_joltage(self, bank, limit=-1):
        # print(f"Calculating possible joltage for {bank}")
        first_val, first_index = self.first_max_with_index(bank[:limit])
        second_val, second_index = self.first_max_with_index(bank[first_index+1:])
        # print(bank[:-1])
        # print(bank[first_index+1:])
        # print(f"Selected values: {first_val}@{first_index}, {second_val}@{first_index+second_index+1}")
        return (first_val * 10) + second_val

    def part1(self, input_data):
        power_sum = 0
        for line in input_data:
            power_sum += self.larget_possible_joltage(line)
        return power_sum

    def part2(self, input_data):
        power_sum = 0
        for line in input_data:
            last_index = -1
            max_joltage = 0
            for i in range(12):
                range_start = last_index+1
                range_end = -(11-i)
                if i == 11:
                    range_end = len(line)
                # print(f"Iteration: {i}, Bank: {line}, last_index: {last_index}, Range: {range_start} {range_end} {line[range_start:range_end]}")
                next_joltage, next_index = self.first_max_with_index(line[range_start:range_end])
                max_joltage *= 10
                max_joltage += next_joltage
                last_index = last_index + next_index + 1
                # print(f"Selected {next_joltage}, new max joltage: {max_joltage}")
            power_sum += max_joltage
        return power_sum

Problem3().solve()