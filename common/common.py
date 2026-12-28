import pathlib
import re
import platform

EXAMPLE = "example"
PUZZLE = "puzzle"
PATH_ROOT = "\\".join([*str(pathlib.Path.cwd()).split("\\")[:-2], "input", str(pathlib.Path.cwd()).split("\\")[-1], ''])

class Solution:
    num = None
    examples = None
    suppress_actual = None
    debug = None

    def __init__(self, examples=1, suppress_actual=False, debug=False):
        self.num = self.get_problem_number()
        self.examples = examples
        self.suppress_actual = suppress_actual
        self.debug = debug

    def get_problem_number(self):
        class_name = type(self).__name__
        if class_name == "Solution":
            return 0
        else:
            return int(re.search(r"\d+", class_name).group())

    def read_input(self, input_type):
        seperator = "/"
        if platform.system() == "Windows":
            seperator = "\\"
        file_dir = f"{PATH_ROOT}{self.num}{seperator}"
        filename = f"{file_dir}{input_type}.txt"
        dir_path = pathlib.Path(file_dir)
        file_path = pathlib.Path(filename)
        if file_path.exists():
            return pathlib.Path(filename).read_text().split("\n")
        else:
            if not dir_path.exists():
                pathlib.Path(file_dir).mkdir()
            pathlib.Path(filename).open('w').close()
            return []

    def parse_input(self, input_data):
        return input_data

    def part1(self, input_data):
        return input_data

    def part2(self, input_data):
        return input_data

    def log(self, message):
        if self.debug:
            print(message)

    def solve(self):
        print("PART 1\n---------")
        for i in range(self.examples):
            example_num = str(i+1)
            if i == 0:
                example_num = ''
            print(f"Example{' ' + example_num if i!=0 else '' }: {self.part1(self.parse_input(self.read_input(EXAMPLE+example_num)))}")
        if not self.suppress_actual:
            print(f"Actual: {self.part1(self.parse_input(self.read_input(PUZZLE)))}")
        print("\nPART 2\n---------")
        for i in range(self.examples):
            example_num = str(i+1)
            if i == 0:
                example_num = ''
            print(f"Example{' ' + example_num if i!=0 else '' }: {self.part2(self.parse_input(self.read_input(EXAMPLE+example_num)))}")
        if not self.suppress_actual:
            print(f"Actual: {self.part2(self.parse_input(self.read_input(PUZZLE)))}")