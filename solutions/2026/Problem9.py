from common.common import Solution


class Problem9(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            output.append(list(line))
        return output
    
    def deduce_shape(self, grid, trace):
        up = None
        down = None
        left = None
        right = None
        
        open_up = ['7', 'F', '|']
        open_down = ['L', 'J', '|']
        open_left = ['L', 'F', '-']
        open_right = ['7', 'J', '-']
           
        up_value = grid[trace[0]-1][trace[1]] if trace[0]-1 >= 0 else '#'
        down_value = grid[trace[0]+1][trace[1]] if trace[0]+1 < len(grid) else '#'
        left_value = grid[trace[0]][trace[1]-1] if trace[1]-1 >= 0 else '#'
        right_value = grid[trace[0]][trace[1]+1] if trace[1]+1 < len(grid[trace[0]]) else '#'
        if up_value != '.':
            up = up_value in open_up
        if down_value != '.':
            down = down_value in open_down
        if left_value != '.':
            left = left_value in open_left
        if right_value != '.':
            right = right_value in open_right
            
        if left and right:
            return '-'
        elif up and down:
            return '|'
        elif up and right:
            return "L"
        elif up and left:
            return "J"
        elif down and right:
            return "F"
        elif down and left:
            return '7' 
        elif (right or right is None) and (down or down is None) and left is False and up is False:
            return 'F'
        elif (left or left is None) and (down or down is None) and up is False and right is False:
            return '7'
        elif (up or up is None) and (right or right is None) and left is False and down is False:
            return 'L'
        elif (up or up is None) and (left or left is None) and right is False and down is False:
            return 'J'
        elif (up or up is None) and (down or down is None) and right is False and left is False:
            return '|'
        elif (left or left is None) and (right or right is None) and up is False and down is False:
            return '-'
        return None
    
    def calculate_print_time(self, grid):
        base_cost = {
            '|': 2,
            '-': 3,
            'F': 5,
            '7': 7,
            'L': 11,
            'J': 13,
            '.': 0,
            '#': 0
        }
        row_scale = 1
        col_scale = 1000
        
        cost = 0
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                cost += base_cost[cell] * (1 + (i*row_scale) + (j*col_scale))
        return cost
    
    def pretty_print(self, grid):
        for row in grid:
            print(''.join(row))
    
    def part1(self, input_data):
        grid = input_data
        
        broken_traces = []
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                if cell == '.':
                    broken_traces.append((i, j))
        
        dirty = 1
        while broken_traces and dirty > 0:
            dirty = 0
            fixed = []
            for i,trace in enumerate(broken_traces):
                shape = self.deduce_shape(grid, trace)
                if shape:
                    dirty += 1
                    grid[trace[0]][trace[1]] = shape
                    fixed.append(i)
            for idx in reversed(fixed):
                broken_traces.pop(idx)
        self.pretty_print(grid)
        
        return self.calculate_print_time(grid)

Problem9(examples=3).solve()