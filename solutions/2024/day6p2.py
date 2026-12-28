import time
start_time = time.time()
file = open ("../input/day6.in", "r")

board = []
start_pos = []
row_count = 0
movement = {'v': [1,0,'<'], '<': [0,-1,'^'], '^': [-1,0,'>'], '>': [0,1,'v']}

def traverse(obstacle):
    path = []
    cur_pos = start_pos
    direction = board[start_pos[0]][start_pos[1]]
    while True:
        if [cur_pos, direction] not in path:
            path.append([cur_pos,direction])
        else:
            # print(f'Repeated step {[cur_pos, cur_cell]} on {path}')
            return [] # Returned to an already visited position, facing the same direction
        step = movement[direction]
        next_pos = [cur_pos[0] + step[0], cur_pos[1] + step[1]]
        if next_pos[0] < 0 or next_pos[0] >= len(board) or next_pos[1] < 0 or next_pos[1] >= len(
                board[0]):  # Out of bounds
            return path
        next_cell = board[next_pos[0]][next_pos[1]]
        if next_cell == '#' or next_pos == obstacle:  # Turn to avoid obstacle
            direction = step[2]
        elif next_cell == '.' or next_cell in movement.keys():  # Take a step
            cur_pos = next_pos

for line in file:
    print(line.strip())
    board.append(list(line.strip()))
    for start_char in movement.keys():
        try:
            start_pos = [row_count, line.index(start_char)]
        except ValueError:
            pass

    row_count += 1
print(f'starting {start_pos}')

path = traverse([-1,-1])
loops = []
count = 0
for step in path:
    count += 1
    cell = step[0]
    # print(f'Testing obstacle at {cell}')
    if cell != start_pos and cell not in loops:
        if not traverse([cell[0], cell[1]]):
            # for line in new_board:
            #     print(line)
            loops.append(cell)
    if count % 10 == 0:
        print(f'{(count/len(path))*100}%')
print(len(loops))
print(f'Took {time.time()-start_time} seconds')