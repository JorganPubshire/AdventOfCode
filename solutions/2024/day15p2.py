example = False

filename = "day15"

if example:
    filename += "mini"

file = open("../input/" + filename + ".in", "r")

bot_pos = ()
board = []
commands = []
directions = {"<": (0,-1), ">": (0,1), "^": (-1,0), "v": (1,0)}

class Cell:
    def __init__(self, row, col, direction):
        self.value = board[row][col]
        self.orig_row = row
        self.orig_col = col
        self.cur_row = row
        self.cur_col = col
        self.direction = direction
        self.vec = directions[direction]
        self.linked_cell = None
        self.finalized = False

    def get_original_location(self):
        return (self.orig_row, self.orig_col)

    def get_current_location(self):
        return (self.cur_row, self.cur_col)

    def link_cell(self, cell):
        self.linked_cell = cell

    def get_value(self):
        return self.value

    def finalize(self):
        self.finalized = True

    def is_finalized(self):
        return self.finalized

    def step(self):
        self.cur_row += self.vec[0]
        self.cur_col += self.vec[1]

    def __str__(self):
        return f'Value: {self.value}, Origin: [{self.orig_row}, {self.orig_col}], Destination: [{self.cur_row},{self.cur_col}]'

    def can_step(self, from_linked=False):
        # print(f'Checking if cell ({self.orig_row}, {self.orig_col}) with value {self.value} can step in direction {self.direction}')
        next_pos = (self.cur_row + self.vec[0], self.cur_col + self.vec[1])
        next_val = board[next_pos[0]][next_pos[1]]
        if next_val == "#": # Hit wall, can't progress
            # print("Found a wall")
            return False, []
        if next_val == ".": # Empy space, can step if linked can
            # print("Found a floor")
            if from_linked: # Was called by linked
                return True, []
            else: # Need to call linked
                if self.linked_cell:
                    # print("Consulting linked cell")
                    return self.linked_cell.can_step(True)
                else:
                    return True, []
        if next_val in ["[", "]"]:
            # print(f'Found a box part: {next_val}')
            collision_cell = Cell(next_pos[0], next_pos[1], self.direction)
            if self.linked_cell and self.linked_cell.get_current_location() == collision_cell.get_current_location():
                return True, []
            offset = 1
            if next_val == "]":
                offset *= -1
            linked_collision_cell = Cell(next_pos[0], next_pos[1]+offset, self.direction)
            # print(f'Created new cells at {collision_cell.get_current_location()} and {linked_collision_cell.get_current_location()}')
            collision_cell.link_cell(linked_collision_cell)
            linked_collision_cell.link_cell(collision_cell)
            new_cells = [collision_cell, linked_collision_cell]
            # print("Checking if collision cells can step")
            can_collision_step, extra_collisions = collision_cell.can_step()
            can_linked_step, extra_linked = linked_collision_cell.can_step()
            new_cells.extend(extra_collisions)
            new_cells.extend(extra_linked)
            # print(f'Returning {can_collision_step}, {new_cells}')
            return can_collision_step and can_linked_step, new_cells


def print_board():
    for row in board:
        print(" ".join(row))
    print()

def get_amounts_simple(bot_pos, direction, steps):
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
        if board[new_pos[0]][new_pos[1]] == "[" or board[new_pos[0]][new_pos[1]] == "]":
            boxes += 1
        cur_pos = new_pos
    return dots, boxes//2, sequence

def update_board_simple(sequence, dots, boxes):
    new_area = []
    new_area.extend(["]", "["] * boxes)
    new_area.append("@")
    new_area.extend(["."] * dots)
    # print(f'Writing new data {new_area} along path {sequence}')
    for i, cell in enumerate(reversed(sequence)):
        board[cell[0]][cell[1]] = new_area[i]

def update_board_complex(bot_pos, direction, steps): # Create a "scanning edge" that grows as boxes are collided with
    cur_pos = bot_pos
    steps_taken = 0
    for i in range(steps):
        bot_cell = Cell(cur_pos[0], cur_pos[1], direction)
        step, cells = bot_cell.can_step()
        stepped = []
        if step:
            # print(f'Moving cells {list(map(str, cells))}')
            cells.append(bot_cell)
            for cell in cells:
                if cell not in stepped:
                    cell.step()
                    stepped.append(cell)
            # print(f'Moving cells {list(map(str, cells))}')
            for cell in cells:
                cell_original_pos = cell.get_original_location()
                board[cell_original_pos[0]][cell_original_pos[1]] = "."
            # print_board()
            for cell in cells:
                cell_new_pos = cell.get_current_location()
                board[cell_new_pos[0]][cell_new_pos[1]] = cell.get_value()
            # print_board()
            steps_taken += 1
            cur_pos = bot_cell.get_current_location()
        else:
            break
    return steps_taken

def move(bot_pos, direction, number):
    vec = directions[direction]
    # if direction == "<" or direction == ">":
    #     dots, boxes, sequence = get_amounts_simple(bot_pos, direction, number)
    #     print(f'Found {dots} dots and {boxes} boxes along path {sequence}')
    #     if dots > 0:
    #         update_board_simple(sequence, dots, boxes)
    #     return (bot_pos[0] + (dots * vec[0]), bot_pos[1] + (dots * vec[1]))
    # else:
    steps_taken = update_board_complex(bot_pos, direction, number)
    return (bot_pos[0] + (steps_taken * vec[0]), bot_pos[1] + (steps_taken * vec[1]))

board_mode = True
line_count = 0
for line in file:
    if line == "\n":
        board_mode = False
    if board_mode:
        new_line = []
        for char in line.strip():
            if char == "#" or char == ".":
                new_line.extend(list(char*2))
            elif char == "@":
                new_line.extend([char, "."])
            else:
                new_line.extend(["[", "]"])
        try:
            bot_index = new_line.index("@")
            bot_pos = (line_count, bot_index)
        except ValueError:
            pass
        board.append(new_line)
        line_count += 1
    else:
        commands.extend(line.strip())

print_board()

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
    # print_board()

print_board()
total = 0
for i, row in enumerate(board):
    for j, cell in enumerate(row):
        if cell == "[":
            total += i * 100 + j
print(total)

