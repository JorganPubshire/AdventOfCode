from common.common import read_input
import re
from collections import deque

class Circuit:
    def __init__(self, instructions):
        self.wires = {}
        self.instructions = []
        for instruction in instructions:
            self.instructions.append(self.parse_instruction(instruction))

    def parse_instruction(self, instruction):
        match = re.fullmatch(
            "(?P<left>[a-z0-9]+)? ?(?P<operator>AND|OR|NOT|LSHIFT|RSHIFT)? ?(?P<right>[a-z0-9]+)? ?-> (?P<target>\w+)",
            instruction.strip())
        return match.groupdict()

    def get_operand_value(self, operand):
        if operand and operand.isdigit():
            return int(operand)
        if operand and operand in self.wires:
            return self.wires[operand]
        return None

    def verify_operand(self, operand):
        if operand is None or operand.isdigit():
            return True
        return operand in self.wires

    def execute(self):
        queue = deque(self.instructions)
        while queue:
            instruction = queue.popleft()
            if not self.verify_operand(instruction['left']) or not self.verify_operand(instruction['right']):
                queue.append(instruction)
                continue
            if not instruction['operator']:
                self.wires[instruction['target']] = self.get_operand_value(instruction['left'])
            elif instruction['operator'] == 'AND':
                self.wires[instruction['target']] = self.get_operand_value(instruction['left']) & self.get_operand_value(instruction['right'])
            elif instruction['operator'] == 'OR':
                self.wires[instruction['target']] = self.get_operand_value(
                    instruction['left']) | self.get_operand_value(instruction['right'])
            elif instruction['operator'] == 'NOT':
                self.wires[instruction['target']] = (~ self.get_operand_value(instruction['right'])) + 65536
            elif instruction['operator'] == 'LSHIFT':
                self.wires[instruction['target']] = self.get_operand_value(instruction['left']) << self.get_operand_value(instruction['right'])
            elif instruction['operator'] == 'RSHIFT':
                self.wires[instruction['target']] = self.get_operand_value(instruction['left']) >> self.get_operand_value(instruction['right'])
            # print(f"Instruction {instruction} set wire {instruction['target']} to {self.wires[instruction['target']]}")

    def __str__(self):
        value = ""
        for wire in sorted(self.wires):
            value += f"{wire}: {self.wires[wire]}\n"
        return value

    def __repr__(self):
        return str(self)

    def get_value(self, wire):
        return self.wires[wire]

def part1(instructions):
    circuit = Circuit(instructions)
    circuit.execute()
    return circuit.get_value("a")

def part2(instructions):
    return part1(instructions)

data = read_input(7)
data2 = read_input(7, "part2")
print(f"Part 1: {part1(data)}")
print(f"Part 2: {part2(data2)}")