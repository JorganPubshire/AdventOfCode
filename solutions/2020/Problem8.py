from common.common import Solution


class Problem8(Solution):
    def parse_input(self, input_data):
        output = []
        for dat in input_data:
            parts = dat.split(" ")
            output.append((parts[0], int(parts[1])))
        return output

    def part1(self, input_data):
        # print(f"booting up computer with data {input_data}")
        computer = Computer(input_data)
        # print(computer)
        return computer.process()[1]

    def part2(self, input_data):
        for i, instruction in enumerate(input_data):
            if instruction[0] == 'acc':
                continue
            new_instructions = input_data.copy()
            if instruction[0] == 'nop':
                new_instructions[i] = ('jmp', instruction[1])
            else:
                new_instructions[i] = ('nop', instruction[1])
            result = Computer(new_instructions).process()
            if result[0]:
                return result[1]
        return -1



class Computer:
    acc = 0
    instructions = []
    pointer = 0
    processed = set()

    def __init__(self, instructions):
        self.instructions = instructions
        self.processed = set()
        self.acc = 0
        self.pointer = 0

    def process(self):
        while True:
            # Graceful termination of program
            if self.pointer >= len(self.instructions):
                return True, self.acc
            instruction = self.instructions[self.pointer]
            command, value = instruction[0], instruction[1]
            # Loop detected
            if self.pointer in self.processed:
                return False, self.acc
            self.processed.add(self.pointer)
            if command == 'nop':
                pass
            elif command == 'acc':
                self.acc += value
            elif command == 'jmp':
                self.pointer += value - 1
            self.pointer += 1

Problem8().solve()