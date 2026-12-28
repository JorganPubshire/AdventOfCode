import re

example = False

board_rows = 103
board_cols = 101
filename = "day14"
board = []

if example:
    board_rows = 7
    board_cols = 11
    filename += "mini"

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

# Step bots
seconds = 100
for bot in bots:
    bot.step(seconds, board_rows, board_cols)

# Construct output board
for i in range(board_rows):
    row = ["."] * board_cols
    row[board_cols//2] = "X"
    if i == board_rows//2:
        row = ["X"] * board_cols
    board.append(row)

for bot in bots:
    row, col = bot.get_position()
    # print(f'Placing bot at ({row},{col})')
    if board[row][col] == "X":
        continue
    if board[row][col] == ".":
        board[row][col] = "1"
    else:
        board[row][col] = str(int(board[row][col]) + 1)

for line in board:
    print("".join(line))

# Count quadrants, compute safety factor
# Top left
top_left = count_quadrant(0, board_rows//2, 0, board_cols//2)
top_right = count_quadrant(0, board_rows//2, board_cols//2+1, board_cols)
bottom_right = count_quadrant(board_rows//2+1, board_rows, board_cols//2+1, board_cols)
bottom_left = count_quadrant(board_rows//2+1, board_rows, 0, board_cols//2)
print(f'Top left: {top_left}, Top right: {top_right}, Bottom left: {bottom_left}, Bottom right: {bottom_right}, Safety: {top_left*top_right*bottom_left*bottom_right}')