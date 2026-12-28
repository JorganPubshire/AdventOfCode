from collections import deque
from time import time

file = open("../input/day12.in", "r")

start = time()
board = []
regions = []
flooded = []


def in_bounds(cell):
    return cell[0] >= 0 and cell[0] < len(board) and cell[1] >= 0 and cell[1] < len(board[0])

def neighbors(cell):
    cell_val = board[cell[0]][cell[1]]
    neighbor_cells = []
    # print(f'Finding neighbors for cell {cell}')
    for vec in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_cell = (cell[0] + vec[0], cell[1] + vec[1])
        # print(f'Testing cell {new_cell}')
        if in_bounds(new_cell) and board[new_cell[0]][new_cell[1]] == cell_val:
            # print("Neighbor found")
            neighbor_cells.append(new_cell)
        # else:
        #     if in_bounds(new_cell):
        #         print(f'Neighbor not found: {cell}:{cell_val} != {new_cell}:{board[new_cell[0]][new_cell[1]]}')
        #     else:
        #         print(f'Neighbor not found: {new_cell } out of bounds')
    return neighbor_cells

def flood(cell):
    region = []
    perimeter = 0
    queue = deque([cell])
    while queue:
        cur_cell = queue.popleft()
        # print(f'Flooding cell: {cur_cell}')
        if cur_cell in flooded:
            # print("Already flooded")
            continue
        region.append(cur_cell)
        flooded.append(cur_cell)
        neighbor_cells = neighbors(cur_cell)
        perimeter += 4-len(neighbor_cells)
        # print(f'Found {len(neighbor_cells)} neighbors: {neighbor_cells}')
        for neighbor_cell in neighbor_cells:
            queue.append(neighbor_cell)
        # print(f'Queue: {queue}')
    return perimeter, region

for line in file:
    board.append(list(line.strip()))
    print(line.strip())

for i in range(len(board)):
    for j in range(len(board[i])):
        key = (i, j)
        if key not in flooded:
            # print(f'Starting flood at {key}')
            flood_perimeter, flood_region = flood((i, j))
            # print(f'Flood returned: {flood_region} with area {len(flood_region)} and perimeter {flood_perimeter}')
            if flood_region:
                regions.append((flood_region, flood_perimeter))

total = 0
for region in regions:
    key = region[0][0]
    # print(f'Region of {board[key[0]][key[1]]} has area {len(region[0])} and perimeter {region[1]}')
    # print(region[0])
    total += len(region[0]) * region[1]

print(total)
print(f'Took {time() - start} seconds')