from common.common import Solution
import re
from collections import deque

class Problem6(Solution):
    def parse_input(self, input_data):
        output = {}
        base_pattern = r"^(.+) bags contain (.+)$"
        sub_pattern = r"(\d+) (\w+ \w+) bags?[,.]"
        for rule in input_data:
            base_match = re.match(base_pattern, rule)
            source = base_match.group(1)
            contents_string = base_match.group(2)
            contents = []
            sub_matches = re.findall(sub_pattern, contents_string)
            for sub_match in sub_matches:
                contents.append((int(sub_match[0]), sub_match[1]))
            output[source] = contents
        return output

    def part1(self, input_data):
        matrix = BagAdjacency(input_data)
        contains_gold = set()
        bag_queue = deque(["shiny gold"])
        while len(bag_queue) > 0:
            cur_bag = bag_queue.popleft()
            if cur_bag in contains_gold:
                continue
            if cur_bag != "shiny gold":
                contains_gold.add(cur_bag)
            contained_by = matrix.get_containing_bags(cur_bag)
            for bag in contained_by:
                bag_queue.append(bag)
        return len(contains_gold)

    def part2(self, input_data):
        adj = BagAdjacency(input_data)
        bag_queue = deque([(1, "shiny gold")])
        acc = -1
        while len(bag_queue) > 0:
            cur_bag = bag_queue.popleft()
            acc += cur_bag[0]
            containing_bags = adj.get_bag_contents_with_quantity(cur_bag[1])
            for bag in containing_bags:
                bag_queue.append((cur_bag[0] * bag[0] ,bag[1]))
        return acc

class BagAdjacency:
    bags = None
    matrix = None

    def __init__(self, bag_data):
        self.bags = list(bag_data.keys())
        self.matrix = []
        for bag1 in self.bags:
            bag_adjacency = []
            contents = bag_data[bag1]
            for bag2 in self.bags:
                count = 0
                for content in contents:
                    if content[1] == bag2:
                        count = content[0]
                bag_adjacency.append(count)
            self.matrix.append(bag_adjacency)

    def __str__(self):
        output = "\n"
        for line in self.matrix:
            output += str(line) + "\n"
        return output

    def get_bag_contents(self, bag_type):
        index = self.bags.index(bag_type)
        contents = self.matrix[index]
        output = []
        for i in range(len(contents)):
            if contents[i] > 0:
                output.append(self.bags[i])
        return output

    def get_bag_contents_with_quantity(self, bag_type):
        index = self.bags.index(bag_type)
        contents = self.matrix[index]
        output = []
        for i in range(len(contents)):
            if contents[i] > 0:
                output.append((contents[i], self.bags[i]))
        return output

    def get_containing_bags(self, bag_type):
        index = self.bags.index(bag_type)
        output = []
        for i in range(len(self.matrix)):
            if self.matrix[i][index] > 0:
                output.append(self.bags[i])
        return output

    def get_containing_bags_with_quantity(self, bag_type):
        index = self.bags.index(bag_type)
        output = []
        for i in range(len(self.matrix)):
            quantity = self.matrix[i][index]
            if quantity > 0:
                output.append((quantity, self.bags[i]))
        return output

    def get_empty_bags(self):
        output = []
        for i, bag in enumerate(self.bags):
            contents = self.matrix[i]
            count = 0
            for content in contents:
                count += content
            if count == 0:
                output.append(bag)
        return output

Problem6().solve()
# Create list of rules, bag type -> contents
# Part 1: For each starting bag type, traverse until a shiny gold is found
# Speed optimizations: memo, traverse from gold bags up to starting points
