file = open ("../input/day4.in", "r")

def search(grid, target, row, col, row_step, col_step):
    if row < 0 or row >= len(grid):
        return 0
    if col < 0 or col >= len(grid[row]):
        return 0
    if grid[row][col] != list(target)[0]:
        return 0
    elif len(target) == 1:
        return 1
    else:
        return search(grid, target[1:], row + row_step, col + col_step, row_step, col_step)


board = []
rows = 0
cols = 0
count = 0
word = "XMAS"

for line in file:
    board.append(list(line.strip()))
    rows += 1
    cols = len(board[rows - 1])
    print(board[rows - 1])
file.close()
print(f'rows: {rows}, cols: {cols}')

for i in range(rows):
    for j in range(cols):
        count += search(board, word, i, j, 0, 1) # Check right
        count += search(board, word, i, j, 1, 1) # Check right down
        count += search(board, word, i, j, 1, 0) # Check down
        count += search(board, word, i, j, 1, -1) # Check left down
        count += search(board, word, i, j, 0, -1) # Check left
        count += search(board, word, i, j, -1, -1) # Check left up
        count += search(board, word, i, j, -1, 0) # Check up
        count += search(board, word, i, j, -1, 1) # Check up right
print(f'total words: {count}')