from common.common import Solution


class Problem1(Solution):
    def parse_input(self, input_data):
        output = set()
        for item in input_data:
            output.add(int(item))
        return output

    def part1(self, input_data):
        return self.set_based_solution(input_data)

    def part2(self, input_data):
        return self.set_based_solution(input_data, 3)

    def set_based_solution(self, input_data, parts=2, target=2020, banned=[]):
        for num in input_data:
            if num in banned:
                continue
            other_num = target - num
            if parts == 2:
                if other_num in input_data:
                    return num * other_num
            else:
                new_ban = banned.copy()
                new_ban.append(num)
                sub_val = self.set_based_solution(input_data, parts - 1, other_num, new_ban)
                if sub_val > 0:
                    return num * sub_val
        return -1

Problem1().solve()