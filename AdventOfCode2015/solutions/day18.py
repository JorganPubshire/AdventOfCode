from common.common import read_input, get_neighbors

def next_value(cell, grid, locked_cells=None):
    if cell in locked_cells:
        return "#"
    neighbor_count = len(get_neighbors(cell, grid, "#", True))
    cell_value = grid[cell[0]][cell[1]]
    # print("Grid: " + str(grid))
    # print("Cell val: " + cell_value)
    new_value = cell_value
    if cell_value == "#" and neighbor_count not in [2,3]:
        # print("Toggling off")
        new_value = "."
    elif cell_value == "." and neighbor_count == 3:
        # print("Toggling on")
        new_value = "#"
    return new_value


def step_board(grid, lock_corners=False):
    locked = []
    if lock_corners:
        locked = [(0 ,0), (0, len(grid[0])-1), (len(grid)-1, 0), (len(grid)-1, len(grid[0])-1)]
        for cell in locked:
            grid[cell[0]][cell[1]] = "#"
    new_grid = []
    for i in range(len(grid)):
        new_row = []
        for j in range(len(grid[i])):
            new_row.append(next_value((i,j), grid, locked))
        new_grid.append(new_row)
        # print(new_row)
    return new_grid

def mini(grid):
    for i in range(4):
        grid = step_board(grid)
        # print("------")
    count = 0
    for row in grid:
        count += row.count("#")
        # print("".join(row))
    return count

def mini2(grid):
    for i in range(5):
        grid = step_board(grid, True)
    count = 0
    for row in grid:
        count += row.count("#")
    return count

def part1(grid):
    for i in range(100):
        grid = step_board(grid)
    count = 0
    for row in grid:
        count += row.count("#")
    return count

def part2(grid):
    for i in range(100):
        grid = step_board(grid, True)
    count = 0
    for row in grid:
        count += row.count("#")
    return count

data_mini = read_input(18, "mini")
data_in = read_input(18)
mini_board = []
for line in data_mini:
    mini_board.append(list(line.strip()))
#     print(mini_board[-1])
# print("-----")
board = []
for line in data_in:
    board.append(list(line.strip()))


print(f"Sample: {mini(mini_board)}")
print(f"Part 1: {part1(board)}")
data_mini = read_input(18, "mini")
data_in = read_input(18)
mini_board = []
for line in data_mini:
    mini_board.append(list(line.strip()))
#     print(mini_board[-1])
# print("-----")
board = []
for line in data_in:
    board.append(list(line.strip()))
print(f"Sample 2: {mini2(mini_board)}")
print(f"Part 2: {part2(board)}")