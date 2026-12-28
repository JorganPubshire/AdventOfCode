from common.common import Solution


class Problem9(Solution):
    def parse_input(self, input_data):
        return list(map(int, input_data))

    def part1(self, input_data):
        preamble = 25
        if len(input_data) < preamble:
            preamble = 5
        return self.find_corruption(input_data, preamble)

    def part2(self, input_data):
        corrupt = self.part1(input_data)
        return self.find_weakness_value(input_data, corrupt)

    def find_corruption(self, numbers, lookback):
        for i in range(lookback, len(numbers)):
            target_number = numbers[i]
            lookback_index = i - lookback
            corruption = True
            for num1 in numbers[lookback_index:i]:
                for num2 in numbers[lookback_index:i]:
                    if num1 == num2:
                        continue
                    if num1 + num2 == target_number:
                        corruption = False
                        break
                if not corruption:
                    break
            if corruption:
                return target_number
        return -1

    def find_weakness_value(self, numbers, corruption_num):
        for i in range(len(numbers)-1):
            for j in range(i+1,len(numbers)):
                check_range = numbers[i:j]
                if sum(check_range) == corruption_num:
                    return min(check_range) + max(check_range)
        return -1


Problem9().solve()