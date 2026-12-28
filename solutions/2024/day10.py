file = open("../input/day10.in", "r")

board = []
zero_indices = []
moves = [[-1,0],[1,0],[0,-1],[0,1]]

def traverse(idx):
    value = board[idx[0]][idx[1]]
    next_to_traverse = []
    results = set()
    if value == 9:
        return [idx]
    for move in moves:
        next_idx = (idx[0] + move[0], idx[1] + move[1])
        if next_idx[0] >= 0 and next_idx[0] < len(board) and next_idx[1] >= 0 and next_idx[1] < len(board[0]):
            next_value = board[next_idx[0]][next_idx[1]]
            if next_value == value+1:
                next_to_traverse.append(next_idx)
    for next_idx in next_to_traverse:
        results = results.union(traverse(next_idx))
    return results

row_count = 0
for line in file:
    nums = list(map(int,list(line.strip())))
    print(nums)
    board.append(nums)
    for i in range(len(nums)):
        if nums[i] == 0:
            zero_indices.append((row_count, i))
    row_count += 1
print(zero_indices)


results = []
for zero_idx in zero_indices:
    results += list(traverse(zero_idx))
print(len(results))