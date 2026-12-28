from cgi import print_form

file = open("../input/day8.in", "r")

board = []
node_map = {}
antinode_pos = []

def extend_node(start_node, slope, type, scalar):
    print(f'Extending node {type}:{start_node} with slope {slope}*{scalar}')
    new_node = start_node.copy()
    while new_node[0] >= 0 and new_node[0] < len(board) and new_node[1] >= 0 and new_node[1] < len(board[0]):
        if new_node not in antinode_pos:
            antinode_pos.append(new_node.copy())
        new_node[0] += slope[0] * scalar
        new_node[1] += slope[1] * scalar

row_count = 0
for line in file:
    line_arr = list(line.strip())
    print(line_arr)
    board.append(line_arr)
    for i in range(len(line_arr)):
        char = line_arr[i]
        if char == '.':
            continue
        position = [row_count, i]
        if char not in node_map:
            node_map[char] = [position]
        else:
            node_map[char].append(position)
    row_count += 1
print(node_map)

# For each node type, iterate all pairs of that type
# Compute the rise/run between A and B, antinodes are at -(rise/run) from A and +(rise/run) from B
# Check the antinode positions are in bounds, not overlapping a node, then add to result set
for node_type in node_map.keys():
    for i in range(len(node_map[node_type])-1):
        for j in range(i+1, len(node_map[node_type])):
            node_a = node_map[node_type][i]
            node_b = node_map[node_type][j]
            print(f'Comparing nodes at index {i} and {j}: {node_a} and {node_b}')
            slope = [node_b[0]-node_a[0], node_b[1]-node_a[1]]
            extend_node(node_a, slope, node_type, -1)
            extend_node(node_b, slope, node_type, 1)
print(antinode_pos)
print(len(antinode_pos))

# for pos in antinode_pos:
#     board[pos[0]][pos[1]] = '#'
# for line in board:
#     print(line)