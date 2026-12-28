from collections import deque
from time import time

class Cell:
    def __init__(self, row, col, value):
        self.row = row
        self.col = col
        self.value = value
        self.region = None
        self.visited = False

    def indices(self):
        return (self.row, self.col)

    def set_region(self, region):
        self.region = region

    def get_region(self):
        return self.region

    def visit(self):
        self.visited = True

    def is_visted(self):
        return self.visited

    def get_value(self):
        return self.value

    def get_row(self):
        return self.row

    def get_col(self):
        return self.col

class Region:
    def __init__(self):
        self.sides = []
        self.cells = []

    def add_cell(self, cell):
        if cell not in self.cells:
            self.cells.append(cell)

    def get_cells(self):
        return self.cells

    def get_area(self):
        return len(self.cells)

    def add_side(self, side):
        self.sides.append(side)

    def get_sides(self):
        return self.sides

    def get_type(self):
        if not self.cells:
            return None
        return self.cells[0].get_value()

    def get_cost(self):
        return self.get_area() * len(self.get_sides())

file = open("../input/day12.in", "r")

start = time()
board = []
regions = []

vec_n = (-1,0)
vec_e = (0,1)
vec_s = (1,0)
vec_w = (0,-1)
cardinal_vecs = [vec_e, vec_s, vec_w, vec_n]
diag_vecs = [(-1, 1), (-1, -1), (1, -1), (1, 1)]


def in_bounds(cell):
    return cell[0] >= 0 and cell[0] < len(board) and cell[1] >= 0 and cell[1] < len(board[0])

def neighbors(cell, vecs=cardinal_vecs):
    neighbor_cells = []
    # print(f'Finding neighbors for cell {cell}')
    for vec in vecs:
        new_index = (cell.get_row() + vec[0], cell.get_col() + vec[1])
        # print(f'Testing cell {new_cell}')
        if in_bounds(new_index):
            new_cell = board[new_index[0]][new_index[1]]
            if new_cell.get_value() == cell.get_value():
                neighbor_cells.append(new_cell)
    return neighbor_cells

def flood(cell):
    region = Region()
    queue = deque([cell])
    while queue:
        cur_cell = queue.popleft()
        # print(f'Flooding cell: {cur_cell}')
        if cur_cell.is_visted():
            # print("Already flooded")
            continue
        region.add_cell(cur_cell)
        cur_cell.set_region(region)
        cur_cell.visit()
        neighbor_cells = neighbors(cur_cell)
        for neighbor_cell in neighbor_cells:
            queue.append(neighbor_cell)
        # print(f'Queue: {queue}')
    # print(f'Collected a region of {board[cell[0]][cell[1]]} with area {len(region)} and {corners} corners')
    if region.get_area() > 0:
        return region
    else:
        return None

row = 0
for line in file:
    line_arr = list(line.strip())
    cells = []
    for col in range(len(line_arr)):
        cells.append(Cell(row, col, line_arr[col]))
    board.append(cells)
    print(line.strip())
    row += 1

for i in range(len(board)):
    for j in range(len(board[i])):
        cell = board[i][j]
        if not cell.is_visted():
            # print(f'Starting flood at {cell.indices()}')
            region = flood(cell)
            # print(f'Flood returned: {region}')
            if region:
                regions.append(region)

print()
prev_region = None
for i in range(len(board)):
    on_wall = False
    for j in range(len(board[i])):
        cell = board[i][j]
        neighbor_cell = neighbors(cell, [vec_n])
        if not neighbor_cell:
            cell_region = cell.get_region()
            if cell_region != prev_region:
                cell_region.add_side(((i, j),"N"))
                prev_region = cell_region
        else:
            prev_region = None

prev_region = None
for i in range(len(board)):
    for j in range(len(board[i])):
        cell = board[i][j]
        neighbor_cell = neighbors(cell, [vec_s])
        if not neighbor_cell:
            cell_region = cell.get_region()
            if cell_region != prev_region:
                cell_region.add_side(((i,j), "S"))
                prev_region = cell_region
        else:
            prev_region = None

prev_region = None
for j in range(len(board[0])):
    for i in range(len(board)):
        cell = board[i][j]
        neighbor_cell = neighbors(cell, [vec_e])
        if not neighbor_cell:
            cell_region = cell.get_region()
            if cell_region != prev_region:
                cell_region.add_side(((i,j), "E"))
                prev_region = cell_region
        else:
            prev_region = None

prev_region = None
for j in range(len(board[0])):
    for i in range(len(board)):
        cell = board[i][j]
        neighbor_cell = neighbors(cell, [vec_w])
        if not neighbor_cell:
            cell_region = cell.get_region()
            if cell_region != prev_region:
                cell_region.add_side(((i,j), "W"))
                prev_region = cell_region
        else:
            prev_region = None

total = 0
for region in regions:
    print(f"Region of {region.get_type()} has area {region.get_area()} and {len(region.get_sides())} sides for a cost of {region.get_cost()}")
    total += region.get_cost()

print(total)
print(f'Took {time() - start} seconds')