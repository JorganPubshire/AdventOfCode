numeric_encoding = {}
directional_encoding = {}
num_pad = [
    ['7','8','9'],
    ['4','5','6'],
    ['1','2','3'],
    [' ','0','A']
]
num_avoid = (3,0)

d_pad = [
    [' ','^','A'],
    ['<','v','>']
]
d_avoid = (0,0)

def encode(pad, memo, avoid):
    for i_src in range(len(pad)):
        for j_src in range(len(pad[i_src])):
            src = pad[i_src][j_src]
            if src == ' ':
                continue
            for i_dst in range(len(pad)):
                for j_dst in range(len(pad[i_dst])):
                    dst = pad[i_dst][j_dst]
                    if dst == ' ':
                        continue
                    pair = (src, dst)
                    moves = []
                    vert_char = "^"
                    vert_num = i_src - i_dst
                    horiz_char = "<"
                    horiz_num = j_src - j_dst
                    if i_src < i_dst:
                        vert_char = "v"
                        vert_num = i_dst - i_src
                    if j_src < j_dst:
                        horiz_char = ">"
                        horiz_num = j_dst - j_src
                    if i_src == avoid[0]:
                        for count in range(vert_num):
                            moves.append(vert_char)
                        for count in range(horiz_num):
                            moves.append(horiz_char)
                    else:
                        for count in range(horiz_num):
                            moves.append(horiz_char)
                        for count in range(vert_num):
                            moves.append(vert_char)

                    memo[pair] = moves

encode(num_pad, numeric_encoding, num_avoid)
encode(d_pad, directional_encoding, d_avoid)

def get_moves(sequence, encoding):
    moves = []
    prev_input = "A"
    for cur_input in sequence:
        moves.extend(encoding[(prev_input, cur_input)])
        moves.append("A")
        prev_input = cur_input
    return moves

print(numeric_encoding)
print(directional_encoding)
print()

file = open("../input/day21.in", "r")
codes = list(map(lambda x: list(x.strip()), file.readlines()))
file.close()

total_complexity = 0
for code in codes:
    layer_1 = get_moves(code, numeric_encoding)
    layer_2 = get_moves(layer_1, directional_encoding)
    layer_3 = get_moves(layer_2, directional_encoding)
    complexity = len(layer_3) * int("".join(code[:-1]))
    total_complexity += complexity
    print("".join(layer_3))
    print("".join(layer_2))
    print("".join(layer_1))
    print(f'{"".join(code)}: {complexity}')
    print("************")
print(total_complexity)