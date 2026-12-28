from common.common import Solution

class Safe():
    pointer = None
    max_value = None

    def __init__(self, max_value=100):
        self.pointer = 50
        self.max_value = max_value

    def rotate(self, direction, amount):
        if direction == 'L':
            self.pointer = self.pointer - amount
            while self.pointer < 0:
                self.pointer += self.max_value
        elif direction == 'R':
            self.pointer = (self.pointer + amount) % self.max_value
        # print(f"Rotated {direction} by {amount}: {self.pointer}")
        return self.pointer

    def rotate_with_0_detection(self, direction, amount):
        counter = 0
        for i in range(amount):
            if direction == 'L':
                self.pointer = self.pointer - 1
            elif direction == 'R':
                self.pointer = self.pointer + 1
            if self.pointer < 0:
                self.pointer += self.max_value
            elif self.pointer >= self.max_value:
                self.pointer -= self.max_value
            if self.pointer == 0:
                counter += 1
        # print(f"Rotated {direction} by {amount}: {counter}")
        return counter

class Problem1(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append((line[0],int(line[1:])))
        return output

    def part1(self, input_data):
        safe = Safe()
        count_0 = 0
        for line in input_data:
            if not safe.rotate(*line):
                count_0 += 1
        return count_0

    def part2(self, input_data):
        safe = Safe()
        count_0 = 0
        for line in input_data:
            count_0 += safe.rotate_with_0_detection(*line)
        return count_0


Problem1().solve()