import re
from collections import deque

from common.common import Solution

class Room:
    room_id = None
    recursive = None
    mundane = None
    routes = None
    
    def __init__(self, room_id, recursive, mundane):
        self.room_id = room_id
        self.recursive = recursive
        self.mundane = mundane
        self.routes = self.find_routes()
        
    def route_distance(self, in_dir, out_dir):
        return self.routes.get(in_dir, {}).get(out_dir, None)
    
    def find_routes(self):
        doors = {}
        for i, row in enumerate(self.mundane):
            for j, val in enumerate(row):
                if i != 0 and i != len(self.mundane) - 1 and j != 0 and j != len(self.mundane[i]) - 1:
                    continue
                if val != '.':
                    continue
                if i == 0:
                    doors['U'] = (i,j)
                elif i == len(self.mundane) - 1:
                    doors['D'] = (i,j)
                elif j == 0:
                    doors['L'] = (i,j)
                elif j == len(self.mundane[i]) - 1:
                    doors['R'] = (i,j)
        routes = {
            'U': {},
            'D': {},
            'L': {},
            'R': {}
        }
        for i, start in doors.items():
            for j, end in doors.items():
                if start == end:
                    continue
                if i in routes[j]:
                    routes[i][j] = routes[j][i]
                else:
                    path = self.path_between(start, end)
                    if path:
                        routes[i][j] = len(path)
        return routes
         
    def path_between(self, start, end):
        queue = deque([(start, [start])])
        visited = {start}
        
        offsets = [(0,1), (1,0), (0,-1), (-1,0)]
        
        while queue:
            coords, path = queue.popleft()
            
            if coords == end:
                return path

            for offset in offsets:
                next_coords = (coords[0] + offset[0], coords[1] + offset[1])
                if 0 <= next_coords[0] < len(self.mundane) and 0 <= next_coords[1] < len(self.mundane[0]) and next_coords not in visited and self.mundane[next_coords[0]][next_coords[1]] == '.':
                    visited.add(next_coords)
                    queue.append((next_coords, path + [coords]))
        return None
    
    def __str__(self):
        return self.room_id
    
    def __repr__(self):
        return self.room_id

class Workshop:
    rooms = None
    grid = None
    
    def __init__(self, rooms, starting_room_id):
        self.rooms = rooms
        self.grid = {0: {0: rooms[starting_room_id]}}

    def expand_n(self, n):
        for i in range(n):
            self.expand()
    
    def expand(self):
        cur_grid = self.grid
        print(f"start size: {len(cur_grid)}x{len(cur_grid[0])}")
        new_grid = {}
        for row in range(len(cur_grid)):
            for col in range(len(cur_grid[row])):
                to_grid = cur_grid[row][col].recursive
                for i in range(len(to_grid)):
                    for j in range(len(to_grid[i])):
                        new_row_idx = (row*len(to_grid))+i
                        new_col_idx = (col*len(to_grid[i]))+j
                        if new_row_idx not in new_grid:
                            new_grid[new_row_idx] = {}
                        new_grid[new_row_idx][new_col_idx] = self.rooms[to_grid[i][j]]
        print(f"end size: {len(new_grid)}x{len(new_grid[0])}")
        self.grid = new_grid

    def print_grid(self, p_grid=None):
        if not p_grid:
            p_grid = self.grid
        lines = []
        for row in range(len(p_grid)):
            line = []
            for col in range(len(p_grid[row])):
                line.append(str(p_grid[row][col]))
            lines.append("".join(line))
        for line in lines:
            print(line)
    
    def print_mundane(self):
        cur_grid = self.grid
        print(f"start size: {len(cur_grid)}x{len(cur_grid[0])}")
        new_grid = {}
        for row in range(len(cur_grid)):
            for col in range(len(cur_grid[row])):
                to_grid = cur_grid[row][col].mundane
                for i in range(len(to_grid)):
                    for j in range(len(to_grid[i])):
                        new_row_idx = (row * len(to_grid)) + i
                        new_col_idx = (col * len(to_grid[i])) + j
                        if new_row_idx not in new_grid:
                            new_grid[new_row_idx] = {}
                        new_grid[new_row_idx][new_col_idx] = to_grid[i][j]
        print(f"end size: {len(new_grid)}x{len(new_grid[0])}")
        self.print_grid(new_grid)
    
    def dist_to_right(self, start_idx):
        queue = deque([(start_idx, 'L', 0)])
        visited = {(start_idx, 'L')}
        
        while queue:
            coords, entry_dir, dist = queue.popleft()
            # print(f"Entered room {self.grid[coords[0]][coords[1]].room_id}@{coords} from {entry_dir}, traveled {dist} so far")
            room = self.grid[coords[0]][coords[1]]
            if coords[1] == len(self.grid[coords[0]])-1 and room.route_distance(entry_dir, 'R'):
                # print(f"Found path to right wall for {dist+room.route_distance(entry_dir, 'R')-1}")
                return dist+room.route_distance(entry_dir, 'R')-1
            
            offsets = {'R': (0,1), 'D':(1,0), 'L':(0,-1), 'U':(-1,0)}
            invert = {'L':'R','R':'L', 'D':'U','U':'D'}
            
            for exit_dir, offset in offsets.items():
                next_coords = (coords[0] + offset[0], coords[1] + offset[1])
                path_dist = room.route_distance(entry_dir, exit_dir)
                if 0 <= next_coords[0] < len(self.grid) and 0 <= next_coords[1] < len(self.grid[next_coords[0]]) and (next_coords, exit_dir) not in visited and path_dist:
                    # print(f"  Can move {exit_dir} to {next_coords} for {path_dist}")
                    visited.add((next_coords, exit_dir))
                    queue.append((next_coords, invert[exit_dir], dist + path_dist))
        # print(f"No viable paths from {start_idx}")
        return None
    
    def min_horizontal_dist(self):
        start_idxs = [(i,0) for i in range(len(self.grid))]
        dists = []
        for idx in start_idxs:
            # print(f"Checking dist from {idx} to right wall")
            dist = self.dist_to_right(idx)
            # print(f"Found dist: {dist}")
            if dist:
                dists.append(dist)
        return min(dists)    
        

class Problem12(Solution):
    def parse_input(self, input_data):
        room_pattern = r"Room \"(\w)\":"
        
        rooms = {}
        
        data = iter(input_data)
        while True:
            room_line = next(data, None)
            self.log(f"Processing {room_line}")
            if not room_line:
                break
            
            room_id = re.match(room_pattern, room_line).group(1)
            recursive = []
            mundane = []
            
            next(data)
            line = next(data)
            while line != '':
                self.log(f"Recursive row: {line}")
                recursive.append(list(line))
                line = next(data)
            line = next(data)
            while line != '':
                self.log(f"Mundane row: {line}")
                mundane.append(list(line))
                line = next(data, '')
            self.log(f"Creating room {room_id}\n{self.pretty(recursive)}\n{self.pretty(mundane)}")
            rooms[room_id] = Room(room_id, recursive, mundane)
            next(data, None)
        return rooms

    def pretty(self, grid):
        output = []
        for row in grid:
            output.append("".join(row))
        return "\n".join(output)
    
    def part1(self, input_data):
        workshop = Workshop(input_data, 'T')
        workshop.expand_n(9)
        print("Done resizing")
        # workshop.print_grid()
        return workshop.min_horizontal_dist()

Problem12(suppress_actual=True,debug=False).solve()