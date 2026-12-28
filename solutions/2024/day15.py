example = False

filename = "day15"

if example:
    filename += "mini"

file = open("../input/" + filename + ".in", "r")

bot_pos = ()
board = []
commands = []
directions = {"<": (0,-1), ">": (0,1), "^": (-1,0), "v": (1,0)}

def print_board():
    for row in board:
        print("".join(row))

def in_bounds(cell):
    return cell[0] >= 0 and cell[0] < len(board) and cell[1] >= 0 and cell[1] < len(board[0])

def get_amounts(bot_pos, direction, steps):
    vec = directions[direction]
    dots = 0
    boxes = 0
    cur_pos = bot_pos
    sequence = [bot_pos]
    while dots < steps:
        new_pos = (cur_pos[0] + vec[0]), (cur_pos[1] + vec[1])
        if board[new_pos[0]][new_pos[1]] == "#":
            return dots, boxes, sequence
        sequence.append(new_pos)
        if board[new_pos[0]][new_pos[1]] == ".":
            dots += 1
        if board[new_pos[0]][new_pos[1]] == "O":
            boxes += 1
        cur_pos = new_pos
    return dots, boxes, sequence

def update_board(sequence, dots, boxes):
    new_area = []
    new_area.extend(["O"] * boxes)
    new_area.append("@")
    new_area.extend(["."] * dots)
    # print(f'Writing new data {new_area} along path {sequence}')
    for i, cell in enumerate(reversed(sequence)):
        board[cell[0]][cell[1]] = new_area[i]

def move(bot_pos, direction, number):
    vec = directions[direction]
    dots, boxes, sequence = get_amounts(bot_pos, direction, number)
    # print(f'Found {dots} dots and {boxes} boxes along path {sequence}')
    if dots > 0:
        update_board(sequence, dots, boxes)
    return (bot_pos[0] + (dots * vec[0]), bot_pos[1] + (dots * vec[1]))

board_mode = True
line_count = 0
for line in file:
    if line == "\n":
        board_mode = False
    if board_mode:
        bot_index = line.find("@")
        if bot_index != -1:
            bot_pos = (line_count, bot_index)
        board.append(list(line.strip()))
        line_count += 1
    else:
        commands.extend(line.strip())

print_board()
print()

i = 0
while i < len(commands):
    command = commands[i]
    command_length = 1
    if i != len(commands) - 1:
        for j in range(i+1, len(commands)):
            if commands[j] == command:
                command_length += 1
            else:
                break
    i += command_length
    # print(f'Executing command {command} {command_length} times')
    bot_pos = move(bot_pos, command, command_length)

print_board()

total = 0
for i, row in enumerate(board):
    for j, cell in enumerate(row):
        if cell == "O":
            total += i * 100 + j
print(total)

