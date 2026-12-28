from common.common import Solution

class Program():
    memory = None

    def __init__(self):
        self.memory = {}

    def set_bit(self, value, bit):
        return value | (1 << bit)

    def clear_bit(self, value, bit):
        return value & ~(1 << bit)

    def apply_mask(self, val):
        if len(val) == 36:
            # print(f"SETTING MASK: {val}")
            return val
        value = int(val)
        mask = list(self.memory['mask'])
        # print(mask)
        for i, override in enumerate(mask):
            bit = 35 - i
            if override == 'X':
                # print(f"SKIPPED {bit}")
                continue
            elif override == '0':
                value = self.clear_bit(value, bit)
                # print(f"CLEARED {bit}: {value}")
            elif override == '1':
                value = self.set_bit(value, bit)
                # print(f"SET {bit}: {value}")
        return value

    def get_masked_addresses(self, value):
        if value == 'mask':
            return ['mask']
        addresses = {''}
        output = []
        mask = self.memory['mask']
        value_bits = format(int(value), '036b')
        for i, bit in enumerate(mask):
            print(f"Evaluating bit {i}: {bit}, set size: {len(addresses)}")
            new_addresses = set()
            for address in addresses:
                new_addresses.add(address + value_bits[i])
            if bit == '0':
                pass
            elif bit == '1':
                for address in addresses:
                    new_addresses.add(address + '1')
            elif bit == 'X':
                for address in addresses:
                    new_addresses.add(address + '0')
                    new_addresses.add(address + '1')
            addresses = new_addresses
        for address in addresses:
            output.append(str(int(address, 2)))
        return output



    def execute(self, command):
        # print(f"Executing {command} with mask {self.memory.get('mask')}")
        self.memory[command[0]] = self.apply_mask(command[1])
        # print(f"Result: {self.memory[command[0]]}")
        return self.memory[command[0]]

    def execute_v2(self, command):
        print(f"executing command: {command}")
        addresses = self.get_masked_addresses(command[0])
        print(f"addresses: {addresses}")
        for address in addresses:
            self.memory[address] = self.apply_mask(command[1])
        return True

    def process(self, instructions):
        for instruction in instructions:
            self.execute(instruction)
        total = 0
        self.memory.pop('mask')
        for key in self.memory:
            # print(f"{key}: {self.memory[key]}")
            total += int(self.memory[key])
        return total

    def process_v2(self, instructions):
        for instruction in instructions:
            self.execute_v2(instruction)
        total = 0
        self.memory.pop('mask')
        for key in self.memory:
            # print(f"{key}: {self.memory[key]}")
            total += int(self.memory[key])
        return total


class Problem14(Solution):
    def parse_input(self, input_data):
        output = []
        for line in input_data:
            line = line.replace('mem[', '')
            line = line.replace(']', '')
            parts = line.split(" = ")
            output.append((parts[0], parts[1]))
        return output

    def part1(self, input_data):
        program = Program()
        return program.process(input_data)

    def part2(self, input_data):
        program = Program()
        return program.process_v2(input_data)

Problem14(examples=2).solve()