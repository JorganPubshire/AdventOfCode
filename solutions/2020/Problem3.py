from common.common import Solution


class Problem3(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append(list(line))
        return output

    @staticmethod
    def traverse(map_data, x_iter, y_iter):
        x_mod = len(map_data[0])
        x, y, count = 0, 0, 0
        while y < len(map_data):
            if map_data[y][x] == "#":
                count += 1
            x += x_iter
            x %= x_mod
            y += y_iter
        return count

    def part1(self, input_data):
        return self.traverse(input_data, 3, 1)

    def part2(self, input_data):
        iters = [(1,1),(3,1),(5,1),(7,1),(1,2)]
        acc = 1
        for iter_val in iters:
            acc *= self.traverse(input_data, iter_val[0], iter_val[1])
        return acc





Problem3().solve()