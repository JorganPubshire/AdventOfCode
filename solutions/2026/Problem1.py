from common.common import Solution

class Problem1(Solution):
    def parse_input(self, input_data):
        return map(int, input_data)
    
    def part1(self, input_data):
        ids = {}
        for id in input_data:
            id_count = ids.get(id, 0)
            ids[id] = id_count + 1
        sorted_ids = sorted(ids.items(), key=lambda x: x[1], reverse=True)
        id_acc = 1
        for i in range(3):
           id_acc *= sorted_ids[i][0]
        return id_acc
    
    def part2(self, input_data):
        ids = {}
        for id in input_data:
            id_count = ids.get(id, 0)
            ids[id] = id_count + 1
        sorted_ids = sorted(ids.items(), key=lambda x: x[1], reverse=False)
        id_acc = 1
        for i in range(3):
            id_acc *= sorted_ids[i][0]
        return id_acc
        

Problem1(suppress_actual=False, debug=True).solve()