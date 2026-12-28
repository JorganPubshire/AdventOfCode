file = open ("../input/day4.in", "r")

def search(grid, row, col):
    if row < 1 or row >= len(grid)-1 or col < 1 or col >= len(grid[row])-1:
        return 0
    if grid[row][col] == 'A':
        word1 = ''.join([grid[row-1][col+1], "A", grid[row+1][col-1]])
        word2 = ''.join([grid[row-1][col-1], "A", grid[row+1][col+1]])
        if (
                (word1 == "SAM" or word1 == "MAS") and
                (word2 == "SAM" or word2 == "MAS")):
            return 1
    return 0


board = []
rows = 0
cols = 0
count = 0

for line in file:
    board.append(list(line.strip()))
    rows += 1
    cols = len(board[rows - 1])
    print(board[rows - 1])
file.close()
print(f'rows: {rows}, cols: {cols}')

for i in range(rows):
    for j in range(cols):
        count += search(board, i, j)
print(f'total X-MAS: {count}')