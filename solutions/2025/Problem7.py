from common.common import Solution


class Problem7(Solution):
    def parse_input(self, input_data):
        output_data = []
        for line in input_data:
            output_data.append(list(line))
        return output_data

    def part1(self, data):
        beams = set()
        for i, row in enumerate(data):
            for j, val in enumerate(row):
                if val == "S":
                    beams.add((i, j))
                    break
            if beams:
                break
        splits = 0
        while beams:
            new_beams = set()
            for beam in beams:
                next_loc = (beam[0]+1, beam[1])
                if 0 <= next_loc[0] < len(data) and 0 <= next_loc[1] < len(data[0]):
                    if data[next_loc[0]][next_loc[1]] == "^":
                        splits += 1
                        new_beams.add((next_loc[0], next_loc[1]-1))
                        new_beams.add((next_loc[0], next_loc[1]+1))
                    else:
                        new_beams.add(next_loc)
            beams = new_beams
        return splits
    
    def set_value(self, data, location, value):
        if 0 <= location[0] < len(data) and 0 <= location[1] < len(data[0]):
            if data[location[0]][location[1]] == ".":
                data[location[0]][location[1]] = value
            elif data[location[0]][location[1]] == "^":
                pass
            else:
                data[location[0]][location[1]] += value
                
    
    def part2(self, data):
        beams = set()
        total = 0
        for i, row in enumerate(data):
            for j, val in enumerate(row):
                if val == "S":
                    data[i+1][j] = 1
                    beams.add((i+1, j))
                    break
            if beams:
                break
        while beams:
            new_beams = set()
            for beam in beams:
                cur_val = data[beam[0]][beam[1]]
                next_loc = (beam[0] + 1, beam[1])
                if 0 <= next_loc[0] < len(data) and 0 <= next_loc[1] < len(data[0]):
                    next_val = data[next_loc[0]][next_loc[1]]
                    if next_val == "^":
                        next_loc1 = (next_loc[0], next_loc[1] - 1)
                        next_loc2 =(next_loc[0], next_loc[1] + 1)
                        self.set_value(data, next_loc1, cur_val)
                        self.set_value(data, next_loc2, cur_val)
                        new_beams.add(next_loc1)
                        new_beams.add(next_loc2)
                    else:
                        new_beams.add(next_loc)
                        if next_val == ".":
                            data[next_loc[0]][next_loc[1]] = cur_val
                        else:
                            data[next_loc[0]][next_loc[1]] = cur_val + next_val
                else:
                    total += cur_val
            beams = new_beams
        # for line in data:
        #     print("".join(list(map(str, line))))
        return total
                
Problem7(suppress_actual=False).solve()