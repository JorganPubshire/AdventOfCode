from common.common import Solution

class Memory():
    sequence = None

    def __init__(self, sequence):
        self.sequence = sequence

    def reverse_index(self, val):
        try:
            it = (i for i in reversed(range(len(self.sequence))) if self.sequence[i] == val)
            next(it)
            return next(it)
        except:
            return -1

    def get_number(self, index):
        # print(f"Starting with {self.sequence}, fetching number {index}")
        if len(self.sequence) < index:
            for i in range(len(self.sequence), index):
                last_idx = self.reverse_index(self.sequence[-1])
                # print(f"Last value is {self.sequence[-1]}, index was {last_idx}")
                new_val = 0
                if last_idx != -1:
                    new_val = (i-1)-last_idx
                # print(f"New value is {new_val}")
                self.sequence.append(new_val)
        # print(self.sequence)
        return self.sequence[-1]

class Problem15(Solution):
    def parse_input(self, input_data):
        output = []
        for dat in input_data[0].split(","):
            output.append(int(dat))
        return output

    def part1(self, input_data):
        memory = Memory(input_data)
        return memory.get_number(2020)

    # def part2(self, input_data):
    #     memory = Memory(input_data)
    #     return memory.get_number(30000000)

Problem15(examples=7).solve()