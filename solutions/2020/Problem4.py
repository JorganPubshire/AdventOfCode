import re
import json

from common.common import Solution

class Problem4(Solution):
    def parse_input(self, input_data):
        passports = []
        acc = ""
        for line in input_data:
            if line == '':
                passports.append(Passport(self.create_dict(acc)))
                acc = ""
            else:
                acc += " " + line
        passports.append(Passport(self.create_dict(acc)))
        return passports

    def create_dict(self, data):
        pattern = r"(\w+:[a-zA-Z0-9#]+)"
        matches = re.findall(pattern, data)
        dict_data = {}
        for value in matches:
            pair = value.split(":")
            dict_data[pair[0]] = pair[1]
        return dict_data

    def height_validation(self, height):
        if "cm" in height:
            return 150 <= int(height[:-2]) <= 193
        elif "in" in height:
            return 59 <= int(height[:-2]) <= 76
        else:
            return False

    def part1(self, input_data):
        # print(input_data)
        count = 0
        for passport in input_data:
            if passport.validate():
                count += 1
        return count

    def part2(self, input_data):
        count = 0
        validation_rules = {
            "byr": lambda x: 1920 <= int(x) <= 2002,
            "iyr": lambda x: 2010 <= int(x) <= 2020,
            "eyr": lambda x: 2020 <= int(x) <= 2030,
            "hgt": lambda x: self.height_validation(x),
            "hcl": lambda x: re.match(r"^#[a-f0-9]{6}$", x),
            "ecl": lambda x: x in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"],
            "pid": lambda x: re.match(r"^[0-9]{9}$", x)
        }
        for passport in input_data:
            if passport.validate(validation_rules):
                count += 1
        return count


class Passport:
    keys = ["byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid", "cid"]
    data = {}

    def __init__(self, payload):
        self.data = payload

    def validate(self, rules={}):
        for key in self.keys:
            if key not in self.data.keys() and key != "cid":
                return False
            if key in rules.keys():
                try:
                    if not rules[key](self.data[key]):
                        return False
                except:
                    return False

        return True

    def __str__(self):
        return json.dumps(self.data)

    def __repr__(self):
        return json.dumps(self.data)

Problem4().solve()