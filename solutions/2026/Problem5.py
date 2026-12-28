import re
from itertools import product

from common.common import Solution
from enum import Enum

class Microwave:
    buttons = None
    timer = None
    
    def __init__(self, buttons):
        self.buttons = []
        self.timer = 0
        
        for button in buttons:
            self.buttons.append(self.Button(self, button))
            self.buttons.append(self.Button(self, "[]"))
    
    def distinct_three_button_values(self):
        values = {0}
        combos = 0
        for button1 in self.buttons:
            for button2 in self.buttons:
                for button3 in self.buttons:
                    combos += 1
                    self.timer = 0
                    button1.press()
                    button2.press()
                    button3.press()
                    values.add(self.timer)
        # print(f"combos: {combos}")
        return list(values)
    
    def distinct_n_button_values(self, n):
        values = {0}
        for combo in product(self.buttons, repeat=n):
            # print(combo)
            self.timer = 0
            for button in combo:
                button.press()
            values.add(self.timer)
        return values
    
    def find_all_values(self):
        values = set()
        gen = {0}
        next_gen = set()
        
        while len(gen) > 0:
            # print(f"seen: {values}, gen: {gen}, next_gen: {next_gen}")
            for value in gen:
                for button in self.buttons:
                    next_gen.add(button.press2(value))
            values.update(gen)
            gen = next_gen
            gen -= values
            next_gen = set()
        return list(values)
    
    class Button:
        microwave = None
        plaintext = None
        action = None
        operand = None
        operand2 = None
        
        def __init__(self, microwave, button):
            self.microwave = microwave
            self.plaintext = button
            button_data = self.parse_button(button)
            # print(button_data)
            self.action = button_data['action']
            if 'operand' in button_data:
                self.operand = button_data['operand']
            if 'operand2' in button_data:
                self.operand2 = button_data['operand2']
        
        def __str__(self):
            return self.plaintext
        
        def __repr__(self):
            return self.plaintext
        
        def parse_button(self, button):
            # print(button)
            patterns = [r"\[(\d)\]", r"\[\*(\d)\]", r"\[/(\d)\]", r"\[(\d)->(\d)\]", r"\[oct\]", r"\[bksp\]", r"\[\]"]
            data = {}
            for i, pattern in enumerate(patterns):
                match = re.match(pattern, button)
                if match:
                    data['action'] = self.ButtonAction(i)
                    if i < 4:
                        data['operand'] = int(match.group(1))
                    if i == 3:
                        data['operand2'] = int(match.group(2))
                    break
            return data
        
        def press(self):
            value = self.microwave.timer
            if self.action == self.ButtonAction.NORMAL:
                if value == 0:
                    value = self.operand
                else:
                    value = (value * 10) + self.operand
            elif self.action == self.ButtonAction.MULTIPLY:
                value *= self.operand
            elif self.action == self.ButtonAction.DIVIDE:
                value = int(value / self.operand)
            elif self.action == self.ButtonAction.REPLACE:
                value = int(str(value).replace(str(self.operand), str(self.operand2)))
            elif self.action == self.ButtonAction.OCTAL:
                value = int(f"{value:o}")
            elif self.action == self.ButtonAction.DELETE:
                value = int(value / 10)
            else:
                pass
            if value < 10000:
                self.microwave.timer = value
                
        def press2(self, value):
            start_value = value
            if self.action == self.ButtonAction.NORMAL:
                if value == 0:
                    value = self.operand
                else:
                    value = (value * 10) + self.operand
            elif self.action == self.ButtonAction.MULTIPLY:
                value *= self.operand
            elif self.action == self.ButtonAction.DIVIDE:
                value = int(value / self.operand)
            elif self.action == self.ButtonAction.REPLACE:
                value = int(str(value).replace(str(self.operand), str(self.operand2)))
            elif self.action == self.ButtonAction.OCTAL:
                value = int(f"{value:o}")
            elif self.action == self.ButtonAction.DELETE:
                value = int(value / 10)
            else:
                pass
            if value < 10000:
                return value
            return start_value
        
        class ButtonAction(Enum):
            NORMAL = 0
            MULTIPLY = 1
            DIVIDE = 2
            REPLACE = 3
            OCTAL = 4
            DELETE = 5
            NULL = 6

class Problem5(Solution):
    def parse_input(self, input_data):
        # print(input_data)
        return input_data[0].split(' ')
    
    def part1(self, input_data):
        # print(input_data)
        microwave = Microwave(input_data)
        values = microwave.distinct_n_button_values(3)
        return sum(values)
    
    def part2(self, input_data):
        microwave = Microwave(input_data)
        values = microwave.find_all_values()
        return sum(values)

Problem5().solve()