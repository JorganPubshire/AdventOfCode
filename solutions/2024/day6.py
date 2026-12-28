file = open ("../input/day6.in", "r")

board = []

current_pos = []
row_count = 0
movement = {'v': [1,0,'<'], '<': [0,-1,'^'], '^': [-1,0,'>'], '>': [0,1,'v']}

for line in file:
    print(line.strip())
    board.append(list(line.strip()))
    for start_char in movement.keys():
        try:
            current_pos = [row_count, line.index(start_char)]
        except ValueError:
            pass

    row_count += 1
print(f'starting {current_pos}')

distinct_steps = 0
while True:
    cur_cell = board[current_pos[0]][current_pos[1]]
    step = movement[cur_cell]
    next_pos = [current_pos[0] + step[0], current_pos[1] + step[1]]
    if  next_pos[0] < 0 or next_pos[0] >= len(board) or next_pos[1] < 0 or next_pos[1] >= len(board[0]): # Out of bounds
        distinct_steps += 1
        break
    next_cell = board[next_pos[0]][next_pos[1]]
    if next_cell == '#': # Turn to avoid obstacle
        board[current_pos[0]][current_pos[1]] = step[2]
    elif next_cell == '.' or next_cell == 'X': # Take a step
        board[current_pos[0]][current_pos[1]] = 'X'
        current_pos = next_pos
        if next_cell == '.':
            distinct_steps += 1
        board[next_pos[0]][next_pos[1]] = cur_cell

print(distinct_steps)