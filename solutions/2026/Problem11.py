import re
from os import access

from common.common import Solution
from enum import Enum

class Computer:
    class Instruction:
        class Action(Enum):
            ADD = 1
            SUB = 2
        class Condition(Enum):
            LT = 1
            GT = 2
        action = None
        value = None
        condition = None
        condition_value = None
        
        def __init__(self, action, value, condition=None, condition_value=None):
            self.action = action
            self.value = value
            self.condition = condition
            self.condition_value = condition_value
        
    acc = None
    logger = None
    
    def __init__(self, logger, acc=0):
        self.acc = acc

    def execute_instruction(self, instruction):
        if instruction.condition:
            if instruction.condition == self.Instruction.Condition.LT:
                if self.acc >= instruction.condition_value:
                    return self.acc
            if instruction.condition == self.Instruction.Condition.GT:
                if self.acc <= instruction.condition_value:
                    return self.acc
        if instruction.action == self.Instruction.Action.ADD:
            self.acc += instruction.value
        else:
            self.acc = instruction.value - self.acc
        return self.acc
            

class Problem11(Solution):
    def parse_input(self, input_data):
        add_pattern = r"acc = acc \+ (-?\d+).*"
        sub_pattern = r"acc = (-?\d+) - acc.*"
        output = []
        for line in input_data:
            add_match = re.match(add_pattern, line)
            sub_match = re.match(sub_pattern, line)
            action = None
            value = None
            condition = None
            condition_value = None
            if add_match:
                action = Computer.Instruction.Action.ADD
                value = int(add_match.group(1))
            else:
                action = Computer.Instruction.Action.SUB
                value = int(sub_match.group(1))
            if 'if' in line:
                if '<' in line:
                    condition = Computer.Instruction.Condition.LT
                else:
                    condition = Computer.Instruction.Condition.GT
                condition_value = int(line.split(' ')[-1])
            output.append(Computer.Instruction(action, value, condition, condition_value))
        return output
        
    def part1(self, input_data):
        computer = Computer(self, 2026)
        for line in input_data:
            computer.execute_instruction(line)
        return computer.acc
                
            

Problem11(suppress_actual=False, debug=True).solve()