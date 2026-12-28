from common.common import Solution


class Problem5(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append((list(line[:7]), list(line[-3:])))
        return output

    def bin_search_range(self, cap, instructions, high_symbol, low_symbol):
        l = 0
        r = cap
        for inst in instructions:
            mid = (l + r) // 2
            if inst == high_symbol:
                l = mid
            elif inst == low_symbol:
                r = mid
            else:
                return -1
        return r

    def bin_search_row(self, instructions):
        return self.bin_search_range(127, instructions[0], "B", "F")

    def bin_search_col(self, instructions):
        return self.bin_search_range(7, instructions[1], "R", "L")

    def compute_seat_id(self, row, col):
        return (row * 8) + col

    def part1(self, input_data):
        ids = []
        for seat_code in input_data:
            seat_row = self.bin_search_row(seat_code)
            seat_col = self.bin_search_col(seat_code)
            ids.append(self.compute_seat_id(seat_row, seat_col))
        return max(ids)

    def part2(self, input_data):
        ids = []
        for seat_code in input_data:
            seat_row = self.bin_search_row(seat_code)
            seat_col = self.bin_search_col(seat_code)
            ids.append(self.compute_seat_id(seat_row, seat_col))
        ids.sort()
        for i, cur_id in enumerate(ids):
            if ids[i+1] != cur_id + 1:
                return cur_id + 1
        return -1

Problem5().solve()