from common.common import Solution


class Problem4(Solution):
    offsets = [(-1,-1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    def parse_input(self, input):
        output = []
        for line in input:
            output.append(list(line))
        return output

    def count_adjacent_rolls(self, board, i, j):
        roll_count = 0
        for offset in self.offsets:
            check_i = i + offset[0]
            check_j = j + offset[1]
            if 0 <= check_i < len(board) and 0 <= check_j < len(board[0]):
                if board[check_i][check_j] == '@':
                    roll_count += 1
        return roll_count

    def count_accessible_rolls(self, board):
        accessible_rolls = []
        for i, row in enumerate(board):
            for j, val in enumerate(row):
                if val == '@':
                    if self.count_adjacent_rolls(board, i, j) < 4:
                        accessible_rolls.append((i, j))
        return accessible_rolls

    def part1(self, input_data):
        return len(self.count_accessible_rolls(input_data))

    def part2(self, input_data):
        removed_count = 0
        while True:
            accessible_rolls = self.count_accessible_rolls(input_data)
            if len(accessible_rolls) == 0:
                break
            for roll_pos in accessible_rolls:
                input_data[roll_pos[0]][roll_pos[1]] = '.'
            removed_count += len(accessible_rolls)
        return removed_count

Problem4().solve()