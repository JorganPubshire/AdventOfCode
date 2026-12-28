from collections import deque

from shapely.geometry import LineString, Point, Polygon

from common.common import Solution

class Problem9(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append(list(map(int,line.split(","))))
        return output

    def compute_rectangle_area(self, point_1, point_2):
        x_distance = point_1[0] - point_2[0] + 1
        y_distance = point_1[1] - point_2[1] + 1
        return abs(x_distance * y_distance)

    def get_counter_points(self, point_1, point_2):
        return [(point_1[0], point_2[1]), (point_2[0], point_1[1])]

    def flood(self, board, flood_from=".", flood_to="X", fill_value="#"):
        flooded = set()
        flood_queue = deque()
        flood_queue.append((0,0))
        while flood_queue:
            cell = flood_queue.popleft()
            flooded.add(cell)
            i, j = cell[0], cell[1]
            if not 0 <= i < len(board) or not 0 <= j < len(board[0]):
                continue
            if board[i][j] == flood_from:
                board[i][j] = flood_to
                neighbors = [(cell[0], cell[1] + 1), (cell[0], cell[1] - 1), (cell[0] + 1, cell[1]), (cell[0] - 1, cell[1])]
                for neighbor in neighbors:
                    if not neighbor in flooded:
                        flood_queue.append(neighbor)
        unflooded = []
        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                if cell == flood_from:
                    board[i][j] = fill_value
                if board[i][j] == fill_value:
                    unflooded.append((j, i))
        return set(unflooded)

    def plot_shape(self, edge_points, draw=False):
        max_x = 0
        max_y = 0
        board = []
        for point in edge_points:
            max_x = max(max_x, point[0])
            max_y = max(max_y, point[1])
        for i in range(max_y + 2):
            row = []
            for j in range(max_x + 2):
                # print(f"({i},{j})")
                if (j,i) in edge_points:
                    row.append("#")
                else:
                    row.append(".")
            board.append(row)
        full_shape_points = self.flood(board)
        if draw:
            for row in board:
                print("".join(row))
        return full_shape_points

    def plot_line(self, point_1, point_2):
        line = []
        if point_1[0] == point_2[0]:
            low = min(point_1[1], point_2[1])
            high = max(point_1[1], point_2[1])
            for i in range(low, high + 1):
                line.append((point_1[0], i))
        elif point_1[1] == point_2[1]:
            low = min(point_1[0], point_2[0])
            high = max(point_1[0], point_2[0])
            for i in range(low, high + 1):
                line.append((i, point_1[1]))
        return line

    def plot_rectangle_outline(self, point_1, point_2):
        counter_points = self.get_counter_points(point_1, point_2)
        lines = []
        for point in counter_points:
            lines += self.plot_line(point, point_1)
            lines += self.plot_line(point, point_2)
        return set(lines)

    def get_shape_lines(self, points):
        lines = []
        for i in range(len(points)):
            point = points[i]
            prev_point = points[i-1]
            lines.append(LineString([point, prev_point]))
        return lines

    def get_rectangle_lines(self, point_1, point_2):
        counter_points = self.get_counter_points(point_1, point_2)
        lines = []
        lines.append(LineString([point_1, counter_points[0]]))
        lines.append(LineString([point_1, counter_points[1]]))
        lines.append(LineString([point_2, counter_points[0]]))
        lines.append(LineString([point_2, counter_points[1]]))
        return lines
    
    def get_shape(self, points):
        return Polygon(points)
    
    def get_rectangle(self, point_1, point_2):
        counter_points = self.get_counter_points(point_1, point_2)
        return Polygon([point_1, counter_points[0], point_2, counter_points[1]])
    
    def check_rectangle_contained_by_shape(self, shape, rect):
        rect_area = rect.area
        overlap_area = shape.intersection(rect).area
        return rect_area == overlap_area

    def part1(self, input_data):
        areas = {}
        count = 0
        for i, point_1 in enumerate(input_data):
            for point_2 in input_data[i+1:]:
                count += 1
                area = self.compute_rectangle_area(point_1, point_2)
                if area not in areas:
                    areas[area] = []
                areas[area].append((point_1, point_2))
        print(count)
        return max(areas.keys())

    def part2(self, input_data):
        rects_to_check = 122760
        areas = {}
        # shape_data must contain fill points too, change back to set
        edge_points = []
        print("Forming shape poly")
        shape = self.get_shape(input_data)
        count = 0
        for i, point_1 in enumerate(input_data):
            for point_2 in input_data[i + 1:]:
                count += 1
                print(f"\rComputing area for rectangle {count}/{rects_to_check}: {(count/rects_to_check)*100}%", end="")
                rect = self.get_rectangle(point_1, point_2)
                if not self.check_rectangle_contained_by_shape(shape, rect):
                    continue
                area = self.compute_rectangle_area(point_1, point_2)
                # print(f"Rectangle area: {area}")
                if area not in areas:
                    areas[area] = []
                areas[area].append((point_1, point_2))
        # print(shape_data)
        # print(areas[max(areas.keys())])
        print()
        return max(areas.keys())
        
        

Problem9(suppress_actual=False).solve()