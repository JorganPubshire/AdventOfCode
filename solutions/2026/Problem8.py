from common.common import Solution


class Problem8(Solution):
    def parse_input(self, input_data):
        data = {
            'seed': input_data[0].split(': ')[1],
            'start': int(input_data[1].split(': ')[1]),
            'length': int(input_data[2].split(': ')[1])
        }
        return data
    
    def part1(self, input_data):
        seed = list(input_data['seed'])
        start = input_data['start']
        length = input_data['length']
        
        step_len = 0
        while len(seed) < start + length:
            step_len += 1
            self.log(f'Executing step {step_len}, seed: {seed}')
            self.log(f"Starting at index {step_len-1}, Selecting {step_len} chars, end index is {2*(step_len-1)+1} value is {seed[step_len-1:2*(step_len-1)+1]}")
            seed.extend(reversed(seed[step_len-1:2*(step_len-1)+1]))
            self.log(f"Ending seed is {seed}")
            
        return ''.join(seed[start-1:start+length-1])

    class Tracker:
        value = None
        segment = None
        idx = None
        parent = None
        
        def __init__(self, value, segment, idx, parent):
            self.value = value
            self.segment = segment
            self.idx = idx
            self.parent = parent
        
        def __repr__(self):
            return f'{self.value}({self.segment}@{self.idx}^{self.parent.segment if self.parent else None}@{self.parent.idx if self.parent else None})'
        
        def __str__(self):
            return self.__repr__()

    def part2(self, input_data):
        seed = list(input_data['seed'])
        start = input_data['start']
        length = input_data['length']
        segments = []
        
        for i, x in enumerate(seed):
            segments.append(self.Tracker(x, 0, i,None))

        step_len = 0
        while len(seed) < start + length:
            step_len += 1
            self.log(f'Executing step {step_len}, seed: {seed}')
            self.log(
                f"Starting at index {step_len - 1}, Selecting {step_len} chars, end index is {2 * (step_len - 1) + 1} value is {seed[step_len - 1:2 * (step_len - 1) + 1]}")
            seed.extend(reversed(seed[step_len - 1:2 * (step_len - 1) + 1]))
            self.log(f"Ending seed is {seed}")
            idx = 0
            for i in reversed(range(step_len - 1,2 * (step_len - 1) + 1)):
                segments.append(self.Tracker(seed[i], step_len, idx, segments[i]))
                idx += 1

        print(segments)

        return ''.join(seed[start - 1:start + length - 1])

Problem8(suppress_actual=False, debug=False).solve()