from collections import deque

file = open("../input/day20.in", "r")

board = []
scores = []
start = ()
end = ()
paths = {}
directions_dict = {">": (0, 1), "<": (0, -1), "^": (-1, 0), "v": (1, 0)}
cheat_directions = {">": (0,2), "<": (0, -2), "^": (-2, 0), "v": (2, 0)}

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
file.close()
print_board()

def in_bounds(cell):
    return 0 <= cell[0] < len(board) and 0 <= cell[1] < len(board[0])

def generate_dirs(distance): # Generate a list of offsets that hit every cell from 0 to distance
    dirs = set()
    for sub_dist in range(1, distance + 1):
        for i in range(sub_dist+1):
            j = sub_dist - i
            dirs.update([(i, j),(-i, j),(i, -j),(-i, -j)])
    return dirs

def offset_cells(cell, offsets):
    score = cell[3]
    cells = []
    for offset in offsets:
        offset_score = score + abs(offset[0]) + abs(offset[1])
        test = (cell[0] + offset[0], cell[1] + offset[1], '*', offset_score)
        if in_bounds(test) and board[test[0]][test[1]] != '#':
            cells.append(test)
    return cells

def neighbors(row, col, score, directions=directions_dict):
    cells = []
    for direction in directions.keys():
        vec = directions[direction]
        test_index = (row + vec[0], col + vec[1], direction, score)
        if in_bounds(test_index) and board[test_index[0]][test_index[1]] != "#":
            cells.append(test_index)
    return cells

def traverse(start_row, start_col, start_direction):
    queue = deque([((start_row, start_col, start_direction, 0), [])])
    while queue:
        payload = queue.popleft()
        # print(f'Processing payload {payload}')
        cell = payload[0]
        path = payload[1]
        row = cell[0]
        col = cell[1]
        direction = cell[2]
        score = cell[3]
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
        next_cells = neighbors(row, col, score + 1)
        # print(f'Found cells at {next_cells}')
        for next_cell in next_cells:
            if next_cell not in path:
                queue.append((next_cell, path.copy()))

cheat_dirs = generate_dirs(20)

def cheat(cell):
    cheat_neighbors = offset_cells(cell, cheat_dirs)
    good_cheats = []
    for cheat_neighbor in cheat_neighbors:
        cheat_row = cheat_neighbor[0]
        cheat_col = cheat_neighbor[1]
        cheat_score = cheat_neighbor[3]
        if cheat_score < scores[cheat_row][cheat_col]:
            saved = scores[cheat_row][cheat_col] - cheat_score
            good_cheats.append(((cell[0], cell[1]), (cheat_row, cheat_col), saved))
    return good_cheats

traverse(start[0], start[1], "^")

base_score = scores[end[0]][end[1]]
path = paths[base_score][0]
cheats = []
cheat_summary = {}
for step in path: # Iterate path, step through wall of depth 1 (could use the neighbors function by updating 1s to 2s)
    cheat_results = cheat(step)
    cheats.extend(cheat_results) # Saved time = saved_score - (path_score+2)
    for result in cheat_results:
        if result[2] in cheat_summary:
            cheat_summary[result[2]] += 1
        else:
            cheat_summary[result[2]] = 1

best_cheat_keys = filter(lambda x: x >= 100, cheat_summary.keys())
total = 0
for cheat_key in best_cheat_keys:
   total += cheat_summary[cheat_key]
print(total)
# for cheat_key in sorted(cheat_summary):
#     print(f'{cheat_key}: {cheat_summary[cheat_key]}')

