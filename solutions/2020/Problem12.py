from bdb import effective

from common.common import Solution

class Ship:
    directions = ["N", "E", "S", "W"]
    direction = None
    movements = None
    waypoint = None

    def __init__(self):
        self.direction = "E"
        self.movements = [0,0,0,0]
        self.waypoint = [1, 10, 0, 0]

    def shift_value(self, degrees):
        return int((degrees / 90) % 4)

    def compute_rotate(self, degrees):
        cur_idx = self.directions.index(self.direction)
        shift = self.shift_value(degrees)
        return self.directions[int((cur_idx + shift) % 4)]

    def rotate(self, degrees):
        self.direction = self.compute_rotate(degrees)

    def move(self, action, amount):
        effective_direction = self.direction
        if action == "F":
            pass
        else:
            effective_direction = action
        self.movements[self.directions.index(effective_direction)] += amount

    def move_to_waypoint(self, times):
        for i in range(len(self.movements)):
            self.movements[i] += self.waypoint[i] * times

    def move_waypoint(self, action, amount):
        self.waypoint[self.directions.index(action)] += amount

    def rotate_waypoint(self, direction, degrees):
        shift = self.shift_value(degrees)
        if direction == "L":
            self.waypoint = self.waypoint[shift:] + self.waypoint[:shift]
        else:
            self.waypoint = self.waypoint[len(self.waypoint) - shift:] + self.waypoint[:len(self.waypoint) - shift]

    def process(self, action, amount):
        if action == "L" or action == "R":
            scalar = 1
            if action == "L":
                scalar = -1
            self.rotate(amount * scalar)
        else:
            self.move(action, amount)

    def process_waypoint(self, action, amount):
        if action == "F":
            self.move_to_waypoint(amount)
        elif action == "L" or action == "R":
            self.rotate_waypoint(action, amount)
        else:
            self.move_waypoint(action, amount)

    def get_distance(self):
        return abs(self.movements[0] - self.movements[2]) + abs(self.movements[1] - self.movements[3])

class Problem12(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append((line[0], int(line[1:])))
        return output

    def part1(self, input_data):
        ship = Ship()
        for line in input_data:
            ship.process(*line)
        return ship.get_distance()

    def part2(self, input_data):
        ship = Ship()
        for line in input_data:
            ship.process_waypoint(*line)
        return ship.get_distance()

Problem12().solve()