from collections import deque
import time
import sys

debug = False

start_time = time.time()

def progress(current, min_val, max_val, start_time, adtl=""):
    elapsed = time.time() - start_time
    percent = (current-min_val) / (max_val - min_val) * 100
    minutes, seconds = divmod(elapsed, 60)
    sys.stdout.write('\r')
    sys.stdout.write("[%-20s] %.1f%% %d:%d %s" % ('='*int(percent/5), percent, minutes, seconds, adtl))
    sys.stdout.flush()

def in_bounds(cell, dims):
    return 0 <= cell[0] < dims[0] and 0 <= cell[1] < dims[1]

def cprint(string, condition=False):
    if debug:
        print(f'{string}')

def neighbors(cell, board_dims, visited, corrupted):
    cprint(f'Neighbors called with {cell}, {board_dims}, {visited}, {corrupted}')
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    cells = []
    for vec in directions:
        test_index = (cell[0] + vec[0], cell[1] + vec[1])
        cprint(f'Testing {test_index}')
        if in_bounds(test_index, board_dims) and test_index not in corrupted and test_index not in visited:
            cells.append(test_index)
    return cells

def traverse(start, end, board_dims, corrupted):
    visited = {start: 0}
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        score =  visited[cell] + 1
        cprint(f'Processing cell {cell}')
        next_cells = neighbors(cell, board_dims, visited, corrupted)
        cprint(f'Found cells at {next_cells}')
        if end in next_cells:
            cprint(f'Found the end!')
            return score
        queue.extend(next_cells)
        visited |= {next_cell:score for next_cell in next_cells}
    return None


file = open("../input/day18.in", "r")
max_corruption = 1024
grid_size = (71,71)
start_cell = (0,0)
end_cell = (grid_size[0]-1,grid_size[1]-1)
data = []
for line in file:
    nums = list(map(int,line.strip().split(',')))
    data.append((nums[1], nums[0]))
file.close()
for i in range(max_corruption, len(data)):
    path_len = traverse(start_cell, end_cell, grid_size, data[:i])
    if path_len is None:
        blocker = data[i-1]
        print()
        print(f'{blocker[1]},{blocker[0]}')
        break
    else:
        progress(i, max_corruption, len(data), start_time, path_len)