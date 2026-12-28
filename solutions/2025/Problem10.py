from common.common import Solution
from collections import deque
import re

class JoltMachine:
    goal = None
    state = None
    buttons = None
    joltage_requirements = None
    
    def __init__(self, goal, buttons, joltage_requirements, logger):
        goal_convert = ['.', '#']
        self.goal =[goal_convert.index(value) for value in goal[1:len(goal)-1]]
        self.joltage_requirements = list(map(int, list(joltage_requirements[1:len(joltage_requirements)-1].split(","))))
        self.state = [0] * len(self.goal)
        self.buttons = []
        self.logger = logger
        for button in [list(map(int, element[1:len(element)-1].split(","))) for element in buttons]:
            button_code = [0] * len(self.state)
            for i in button:
                button_code[i] = 1
            self.buttons.append(button_code)
    
    def calculate_fewest_presses(self):
        init_item = ([0] * len(self.buttons), [0] * len(self.goal))
        # memo = {tuple((init_item[0]): init_item[1]}}
        generation = deque([init_item])
        press_count = 0
        while True:
            next_generation = []
            item = generation.popleft()
            presses = item[0]
            lights = item[1]
            for i, button in enumerate(self.buttons):
                self.logger.log(f"Buttons pressed: {presses}, Pressing button {i}: {button}")
                new_presses = [val if ind != i else val + 1 for ind, val in enumerate(presses)]
                new_lights = [(light + button[ind]) % 2 for ind, light in enumerate(lights)]
                self.logger.log(f"{new_lights} =?= {self.goal}")
                if new_lights == self.goal:
                    print(f"{new_lights}: {new_presses}")
                    return sum(new_presses)
                next_generation.append((new_presses, new_lights))
            generation.extend(next_generation)
            self.logger.log(generation)
    
    def __str__(self):
        return f"{{Goal: {self.goal}, State: {self.state}, Buttons: {self.buttons}, Joltage Requirements: {self.joltage_requirements}}}"
    
    def __repr__(self):
        return self.__str__()
    
    def press_button(self, button_index):
        self.logger.log(f"{self.state} + {self.buttons[button_index]} == ?")
        self.state += self.buttons[button_index]
        self.state %= 2
        self.logger.log(self.state)
        return self.state == self.goal
    
class Problem10(Solution):
    def parse_input(self, input_data):
        input_pattern = r"(\[[\.#]+\]) (\(.+\))+ (\{.+\})"
        output = []
        for line in input_data:
            match = re.match(input_pattern, line)
            output.append(JoltMachine(match.group(1), match.group(2).split(" "), match.group(3), self))
        return output
    
    def part1(self, input_data):
        total = 0
        for item in input_data:
            print(f"Calculating fewest presses for: {item}")
            press_count = item.calculate_fewest_presses()
            print(f"Found solution for {press_count} presses")
            print("=============================================================")
            total += press_count
        return total

Problem10(suppress_actual=False, debug=False).solve()
        