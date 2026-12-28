from common.common import read_input
import re

def make_board():
    board = []
    for i in range(1000):
        line = []
        for j in range(1000):
            line.append(0)
        board.append(line)
    return board

def parse_instruction(instruction):
    match = re.fullmatch("(?P<action>turn on|turn off|toggle) (?P<start>\d+,\d+) through (?P<end>\d+,\d+)", instruction.strip())
    return match.group("action"), tuple(map(int, match.group("start").split(","))), tuple(map(int, match.group("end").split(",")))


def update_board(board, action, start, end):
    for i in range(start[0], end[0] + 1):
        for j in range(start[1], end[1] + 1):
            if action == "turn on":
                value = 1
            elif action == "turn off":
                value = 0
            else:
                value = 1 - board[i][j]
            board[i][j] = value

def update_board_p2(board, action, start, end):
    for i in range(start[0], end[0] + 1):
        for j in range(start[1], end[1] + 1):
            if action == "turn on":
                value = board[i][j] + 1
            elif action == "turn off":
                value = max(board[i][j] - 1, 0)
            else:
                value = board[i][j] + 2
            board[i][j] = value

def part1(instructions):
    board = make_board()
    for instruction in instructions:
        update_board(board, *parse_instruction(instruction))
    total = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            total += board[i][j]
    return total

def part2(instructions):
    board = make_board()
    for instruction in instructions:
        update_board_p2(board, *parse_instruction(instruction))
    total = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            total += board[i][j]
    return total

data = read_input(6)
print(f"Part 1: {part1(data)}")
print(f"Part 2: {part2(data)}")