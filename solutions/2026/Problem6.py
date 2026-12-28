from collections import deque

from encodings.punycode import selective_len

from common.common import Solution

class Problem6(Solution):
    def parse_input(self, input_data):
        adj_dict = {}
        for line in input_data:
            parts = line.split('-')
            from_id = parts[0]
            to_ids = parts[1].split(',')
            if from_id not in adj_dict:
                adj_dict[from_id] = set()
            adj_dict[from_id].update(to_ids)
            for to_id in to_ids:
                if to_id not in adj_dict:
                    adj_dict[to_id] = set()
                adj_dict[to_id].add(from_id)
        return adj_dict

    def distance_to_edge(self, adj_dict, start_id):
        self.log(f"Computing distance for id: {start_id}")
        seen = set()
        cur_gen = {start_id}
        next_gen = set()
        distance = 0
        while len(cur_gen) > 0:
            self.log(f"Checking gen: {cur_gen}")
            for cur_id in cur_gen:
                self.log(f"Verifying {cur_id}")
                neighbors = adj_dict[cur_id]
                if len(neighbors) < 4:
                    self.log(f"{cur_id} is an edge")
                    return distance
                next_gen.update(neighbors)
            seen.update(cur_gen)
            cur_gen = next_gen
            cur_gen -= seen
            next_gen = set()
            distance += 1
        return -1

    def path_between(self, adj_dict, start_id, end_id):
        queue = deque([start_id])
        parent = {start_id: None}
        
        while queue:
            cur_id = queue.popleft()
            
            if cur_id == end_id:
                path = []
                while cur_id is not None:
                    path.append(cur_id)
                    cur_id = parent[cur_id]
                return path[::-1]
            
            for neighbor in adj_dict[cur_id]:
                if neighbor not in parent:
                    parent[neighbor] = cur_id
                    queue.append(neighbor)
        return None

    def rotate_grid(self, grid):
        return [list(row) for row in zip(*grid[::-1])]

    def check_fit(self, grid):
        if len(grid) == 3:
            targets = [(11,20), (10,22), (12,20)]
        else:
            targets = [(47,30), (29,59), (56,35)]

        coords = {'1': None, '2': None, '3': None}
        
        for row, line in enumerate(grid):
            for col, val in enumerate(line):
                if val in coords:
                    coords[val] = (row, col)
        
        offsets = []
        for node_id in coords:
            actual = coords[node_id]
            target = targets[int(node_id)-1]
            offsets.append((target[0]-actual[0], target[1]-actual[1]))
        
        self.log(f"Targets: {targets}, actuals: {coords}, offsets: {offsets}")
        
        if offsets[0] == offsets[1] == offsets[2]:
            return offsets[0]
        return None
        
    def part1(self, input_data):
        max_distance = 0
        max_distance_id = 0
        for start_id in input_data:
            distance = self.distance_to_edge(input_data, start_id)
            if distance > max_distance:
                max_distance = distance
                max_distance_id = start_id
        return max_distance_id
    
    def part2(self, input_data):
        corners = []
        for node_id in input_data:
            if len(input_data[node_id]) == 2:
                corners.append(node_id)
        
        anchor = corners[0]
        corners = corners[1:]
        paths = []
        grid = []
        seen = set()
        for corner in corners:
            paths.append(self.path_between(input_data, anchor, corner))
        longest_path_idx = paths.index(max(paths, key=len))
        corners.pop(longest_path_idx)
        print(f"Anchor: {anchor}, Corners: {corners}, Paths: {paths}, longest_path_idx: {longest_path_idx}")
        start = anchor
        end = corners[0]
        while start is not None and end is not None:
            row = self.path_between(input_data, start, end)
            grid.append(row)
            seen.update(row)
            next_start = set(input_data[row[0]]) - seen
            next_end = set(input_data[row[-1]]) - seen
            if len(next_start) > 0:
                start = next_start.pop()
                end = next_end.pop()
            else:
                start = None
                end = None
        
        self.log(f"Mapped to grid, checking rotation")
        
        offset = self.check_fit(grid)
        rotate_count = 0
        while not offset and rotate_count < 3:
            rotate_count += 1
            grid = self.rotate_grid(grid)
            offset = self.check_fit(grid)
        
        for row, line in enumerate(grid):
            for col, val in enumerate(line):
                if len(grid) == 3 and val is '7':
                    return None
                    # return (row + offset[0], col + offset[1])
                if val == '2026':
                    return (row+offset[0], col+offset[1])
        return None
        
        
        

Problem6(suppress_actual=False, debug=True).solve()