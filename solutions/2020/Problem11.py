from time import sleep

from common.common import Solution


class Problem11(Solution):
    seat_map = None

    def get_neighbors(self, row, col):
        neighbors = []
        offset_vectors = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1,0), (1, 1)]
        for vector in offset_vectors:
            new_row = row + vector[0]
            new_col = col + vector[1]
            if 0 <= new_row < len(self.seat_map) and 0 <= new_col < len(self.seat_map[row]):
                neighbors.append(self.seat_map[new_row][new_col])
        return neighbors

    def get_line_of_sight_neighbors(self, row, col):
        neighbors = []
        offset_vectors = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for vector in offset_vectors:
            for scalar in range(1,max(len(self.seat_map),len(self.seat_map[row]))):
                new_row = row + (scalar * vector[0])
                new_col = col + (scalar * vector[1])
                if 0 <= new_row < len(self.seat_map) and 0 <= new_col < len(self.seat_map[row]):
                    target_cell = self.seat_map[new_row][new_col]
                    if  target_cell.status != ".":
                        neighbors.append(target_cell)
                        break
                else:
                    break
        return neighbors

    def render(self):
        for row in self.seat_map:
            print(row)

    def parse_input(self, input_data):
        self.seat_map = []
        for line in input_data:
            row = []
            for cell in list(line):
                row.append(Seat(cell))
            self.seat_map.append(row)
        for i in range(len(self.seat_map)):
            for j in range(len(self.seat_map[i])):
                self.seat_map[i][j].set_neighbors(self.get_neighbors(i,j))
                self.seat_map[i][j].set_location((i,j))
        return self.seat_map

    def count_occupied_seats(self):
        count = 0
        for row in self.seat_map:
            for seat in row:
                if seat.status == "#":
                    count += 1
        return count

    def part1(self, input_data):
        # self.render()
        while True:
            dirty_count, dirty_seats = 0, []
            for row in self.seat_map:
                for seat in row:
                    dirty = seat.evaluate_change()
                    if dirty:
                        dirty_count += 1
                        dirty_seats.append(seat)
            if dirty_count == 0:
                return self.count_occupied_seats()
            for seat in dirty_seats:
                seat.execute_change()

    def part2(self, input_data):
        for i, row in enumerate(self.seat_map):
            for j, seat in enumerate(row):
                seat.set_neighbors(self.get_line_of_sight_neighbors(i, j))
        for iteration in range(10000):
            dirty_count, dirty_seats = 0, []
            for row in self.seat_map:
                for seat in row:
                    seat.set_tolerance(5)
                    dirty = seat.evaluate_change()
                    if dirty:
                        dirty_count += 1
                        dirty_seats.append(seat)
            if dirty_count == 0:
                # print(f"Completed on iteration {iteration}")
                # self.render()
                return self.count_occupied_seats()
            for seat in dirty_seats:
                seat.execute_change()

class Seat:
    status = None
    neighbors = None
    future_status = None
    tolerance = 4
    location = None

    def __init__(self, starting_status):
        self.status = starting_status

    def get_neighbor_locations(self):
        locations = []
        for neighbor in self.neighbors:
            locations.append(neighbor.location)
        return locations

    def set_location(self, location):
        self.location = location

    def set_tolerance(self, tolerance):
        self.tolerance = tolerance

    def set_neighbors(self, neighbor_seats):
        self.neighbors = neighbor_seats

    def evaluate_change(self):
        occupied_count = 0
        for neighbor in self.neighbors:
            if neighbor.status == "#":
                occupied_count += 1
        if self.status == "L" and occupied_count == 0:
            self.future_status = "#"
        elif self.status == "#" and occupied_count >= self.tolerance:
            self.future_status = "L"
        else:
            self.future_status = self.status
        return self.future_status != self.status

    def execute_change(self):
        tmp_status = self.status
        self.status = self.future_status
        self.future_status = None
        return tmp_status != self.status

    def __repr__(self):
        return f"({self.status})"

    def __str__(self):
        return f"({self.status})"

Problem11().solve()