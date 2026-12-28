from collections import deque

from common.common import Solution

class ForestMap:
    grid = None
    logger = None
    
    def __init__(self, grid, logger):
        self.grid = grid
        self.logger = logger
    
    def find_corners(self):
        corners = []
        for row, line in enumerate(self.grid):
            if row == len(self.grid) - 1:
                break
            for col, cell in enumerate(line):
                if col == len(self.grid[row]) - 1:
                    break
                if cell == '#':
                    for i in range(1,len(line)-col):
                        if line[col+i] == '#':
                            corners.append(((row, col), i))
        return corners
    
    def verify_squares(self, corners):
        confirmed_squares = []
        for corner in corners:
            if self.verify_square(corner):
                confirmed_squares.append(corner)
        return confirmed_squares
    
    def verify_square(self, corner):
        corner_row, corner_col = corner[0]
        side_length = corner[1]
        if corner_row + side_length >= len(self.grid):
            return False
        return self.grid[corner_row][corner_col] == self.grid[corner_row+side_length][corner_col] == self.grid[corner_row][corner_col+side_length] == self.grid[corner_row+side_length][corner_col+side_length] == '#'
    
    def get_other_corners(self, corner1, corner2):
        slope_row = corner2[0] - corner1[0]
        slope_col = corner2[1] - corner1[1]
        corner3 = (corner1[0] + slope_col, corner1[1] - slope_row)
        corner4 = (corner2[0] + slope_col, corner2[1] - slope_row)
        return [corner3, corner4]
    
    def verify_rotated_square(self, corner1,  corner2):
        slope_row = corner2[0] - corner1[0]
        slope_col = corner2[1] - corner1[1]
        if slope_row > 0 and slope_col > 0:
            other_corners = self.get_other_corners(corner1, corner2)
            corner3 = other_corners[0]
            corner4 = other_corners[1]
            if corner3[0] < len(self.grid) and corner4[0] < len(self.grid) and corner3[1] >= 0 and corner4[1] >= 0:
                return self.grid[corner3[0]][corner3[1]] == self.grid[corner4[0]][corner4[1]] == '#'
        return False
    
    def count_squares(self, allow_rotation=False):
        corners = self.find_corners()
        self.logger.log(f"Found {len(corners)} possible non-rotated squares: {corners}")
        squares = self.verify_squares(corners)
        self.logger.log(f"Found {len(squares)} non-rotated squares: {squares}")
        
        if allow_rotation:
            rotated_squares = []
            trees = deque(self.get_all_trees())
            while len(trees) > 1:
                tree1 = trees.popleft()
                for tree2 in trees:
                    if self.verify_rotated_square(tree1, tree2):
                        other_trees = self.get_other_corners(tree1, tree2)
                        rotated_squares.append((tree1, tree2, other_trees[0], other_trees[1]))
            squares.extend(rotated_squares)
            self.logger.log(f"Found {len(rotated_squares)} rotated squares: {rotated_squares}")
        return len(squares)

    def get_all_trees(self):
        trees = []
        for row in range(len(self.grid)):
            for col in range(len(self.grid[row])):
                if self.grid[row][col] == '#':
                    trees.append((row, col))
        return trees

class Problem3(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append(list(line))
        return output
    
    def part1(self, input_data):
        forest_map = ForestMap(input_data, self)
        return forest_map.count_squares()
    
    def part2(self, input_data):
        forest_map = ForestMap(input_data, self)
        return forest_map.count_squares(allow_rotation=True)

Problem3(examples=5, debug=False, suppress_actual=False).solve()