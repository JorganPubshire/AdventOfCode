from collections import deque

file = open("../input/day16.in", "r")

board = []
scores = []
start = ()
end = ()
paths = {}
directions = {">": (0, 1), "<": (0, -1), "^": (-1, 0), "v": (1, 0)}

def print_board():
    for row in board:
        print("".join(row))
    print()

for row,line in enumerate(file):
    board.append(list(line.strip()))
    scores.append([0] * len(board[0]))
    start_col = line.find("S")
    end_col = line.find("E")
    if start_col != -1:
        start = (row, start_col)
    if end_col != -1:
        end = (row, end_col)
print_board()

def neighbors(row, col):
    cells = []
    for direction in directions.keys():
        vec = directions[direction]
        test_index = (row + vec[0], col + vec[1], direction)
        if board[test_index[0]][test_index[1]] != "#":
            cells.append(test_index)
    return cells

def traverse(start_row, start_col, start_direction):
    queue = deque([((start_row, start_col, start_direction), [], 0)])
    while queue:
        payload = queue.popleft()
        # print(f'Processing payload {payload}')
        cell = payload[0]
        path = payload[1]
        score = payload[2]
        row = cell[0]
        col = cell[1]
        direction = cell[2]
        # print(f'Standing at ({row}, {col}) with direction {direction}')
        path.append(cell)
        if scores[row][col] == 0 or score < scores[row][col]:
            # print(f'Updating score from {scores[row][col]} to {score}')
            scores[row][col] = score
        else:
            # print(f'Score {scores[row][col]} is better than {score}')
            continue
        if (row, col) == end:
            # print(f'Found the end!')
            if score in paths:
                paths[score].append(path)
            else:
                paths[score] = [path]
            continue
        next_cells = neighbors(row, col)
        # print(f'Found cells at {next_cells}')
        for next_cell in next_cells:
            if next_cell not in path:
                # print(f'Moving to {next_cell}')
                new_score = score + 1
                if next_cell[2] != direction:
                    # print("Turned, adding 1000")
                    new_score += 1000
                queue.append((next_cell, path.copy(), new_score))

print(f'Finding best path from {start} to {end}')
print(f'Path found: {traverse(start[0], start[1], ">")}')
winning_score = min(paths.keys())
winning_paths = paths[winning_score]

distinct_path_cells = []
for path in winning_paths:
    for cell in path:
        board[cell[0]][cell[1]] = cell[2]
print_board()
print(f'Score: {winning_score}')
