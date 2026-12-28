import re
from collections import deque

# Thought process:
# Step once, check all bots. If any one has no neighbors (including diagonals), step again and repeat
# When everyone has a neighbor, print the board and verify the shape.
# If shape is not tree, press continue to keep stepping.
#POSSIBLE PITFALL: Description says "most of the robots should arrange themselves" where are the other ones?

example = False

board_rows = 103
board_cols = 101
filename = "day14"
board = []
flooded = []

if example:
    board_rows = 7
    board_cols = 11
    filename += "mini"

def in_bounds(cell):
    return cell[0] >= 0 and cell[0] < len(board) and cell[1] >= 0 and cell[1] < len(board[0])

def neighbors(cell):
    cell_val = board[cell[0]][cell[1]]
    neighbor_cells = []
    # print(f'Finding neighbors for cell {cell}')
    for vec in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_cell = (cell[0] + vec[0], cell[1] + vec[1])
        # print(f'Testing cell {new_cell}')
        if in_bounds(new_cell) and board[new_cell[0]][new_cell[1]] == cell_val:
            # print("Neighbor found")
            neighbor_cells.append(new_cell)
        # else:
        #     if in_bounds(new_cell):
        #         print(f'Neighbor not found: {cell}:{cell_val} != {new_cell}:{board[new_cell[0]][new_cell[1]]}')
        #     else:
        #         print(f'Neighbor not found: {new_cell } out of bounds')
    return neighbor_cells

def flood(cell):
    region = []
    queue = deque([cell])
    while queue:
        cur_cell = queue.popleft()
        # print(f'Flooding cell: {cur_cell}')
        if cur_cell in flooded:
            # print("Already flooded")
            continue
        region.append(cur_cell)
        flooded.append(cur_cell)
        neighbor_cells = neighbors(cur_cell)
        # print(f'Found {len(neighbor_cells)} neighbors: {neighbor_cells}')
        for neighbor_cell in neighbor_cells:
            queue.append(neighbor_cell)
        # print(f'Queue: {queue}')
    return region

class Bot:
    def __init__(self, row, col, vel_row, vel_col):
        self.row = row
        self.col = col
        self.vel_row = vel_row
        self.vel_col = vel_col
        # print(f'Constructed Bot at position ({self.row},{self.col}) with velocity ({self.vel_row},{self.vel_col})')

    def get_position(self):
        return self.row, self.col

    def step(self, num, rows, cols):
        for i in range(num):
            new_row = self.row + self.vel_row
            new_col = self.col + self.vel_col
            if new_row >= rows:
                # print(f'New row val {new_row} exceeds board rows {rows}')
                new_row = new_row % rows
                # print(f'Normalized to {new_row}')
            elif new_row < 0:
                # print(f'New row val {new_row} less than zero')
                new_row += rows
                # print(f'Normalized to {new_row}')
            if new_col >= cols:
                # print(f'New col val {new_col} exceeds board cols {cols}')
                new_col = new_col % cols
                # print(f'Normalized to {new_col}')
            elif new_col < 0:
                # print(f'New col val {new_col} less than zero')
                new_col += cols
                # print(f'Normalized to {new_col}')
            self.row = new_row
            self.col = new_col
        # print(f'Bot at position ({self.row},{self.col}) after step {num}')

def extract_nums(string, offset=0):
    nums = list(map(int, re.findall(r'-?\d+',string)))
    if offset > 0:
        for i in range(len(nums)):
            nums[i] = nums[i] + offset
    return nums

def count_quadrant(min_row, max_row, min_col, max_col):
    total = 0
    for row in range(min_row, max_row):
        for col in range(min_col, max_col):
            if board[row][col] == '.':
                continue
            total += int(board[row][col])
    return total

file = open("../input/" + filename + ".in", "r")

bots = []

# Read inputs
for line in file:
    nums = extract_nums(line)
    bots.append(Bot(nums[1], nums[0], nums[3], nums[2]))
file.close()

critical_mass = 25
seconds = 0
tree_found = False
while True:
    board = []
    flooded = []
    # Construct output board
    for i in range(board_rows):
        row = ["."] * board_cols
        board.append(row)

    for bot in bots:
        bot.step(1, board_rows, board_cols)
        row, col = bot.get_position()
        board[row][col] = "#"

    for bot in bots:
        row, col = bot.get_position()
        region = flood((row, col))
        if region:
            if len(region) > critical_mass:
                for line in board:
                    print("".join(line))
                confirm = input("Is this a Christmas tree? (Y/n): ")
                if confirm.strip().lower() == "y" or confirm.strip() == "":
                    tree_found = True
                    break

    seconds += 1
    if tree_found:
        break

print()
print(seconds)