from collections import deque

from common.common import Solution


class Problem10(Solution):
    def parse_input(self, input_data):
        output = []
        region = []
        for line in input_data:
            if line == '':
                output.append(region)
                region = []
                continue
            region.append(list(line))
        output.append(region)
        return output
    
    def solve_region(self, grid):
        count = 0
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                if cell == '@':
                    self.log(f"Pathing robot at ({i},{j}) to safety")
                    path = self.move_robot_to_safety(grid, (i, j))
                    self.log(f"Found path: {path}, len: {len(path)}")
                    count += len(path)-1
        return count
    
    def move_robot_to_safety(self, grid, robot_coords):
        queue = deque([(robot_coords, [])])
        
        while len(queue) > 0:
            current = queue.popleft()
            coords = current[0]
            path = current[1]
            path.append(coords)
            neighbors = []
            if coords[0]-1 >= 0 and grid[coords[0]-1][coords[1]] != '#':
                neighbors.append((coords[0]-1, coords[1]))
            if coords[0]+1 < len(grid) and grid[coords[0]+1][coords[1]] != '#':
                neighbors.append((coords[0]+1, coords[1]))
            if coords[1]-1 > 0 and grid[coords[0]][coords[1]-1] != '#':
                neighbors.append((coords[0], coords[1]-1))
            if coords[1]+1 < len(grid[0]) and grid[coords[0]][coords[1]+1] != '#':
                neighbors.append((coords[0], coords[1]+1))
            
            for neighbor in neighbors:
                if grid[neighbor[0]][neighbor[1]] == 'S':
                    path.append(neighbor)
                    return path
                if neighbor not in path:
                    queue.append((neighbor, path.copy()))
        return None
                    
                
    
    def part1(self, input_data):
        prod = 1
        for i, region in enumerate(input_data):
            self.log(f"Solving region {i}")
            region_count = self.solve_region(region)
            self.log(f"Solved region in {region_count} instructions")
            prod *= region_count
        return prod

Problem10(debug=False).solve()